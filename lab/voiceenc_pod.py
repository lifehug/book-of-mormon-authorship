"""BOM-101 full size: drive the voice-trained encoder's run on one rented H100 (lab).

The owner approved one run on 2026-12-05 (one H100; first community at $2.69/h, then, with no
community stock, one Secure H100 PCIe at no more than $2.99/h; total spend
at most $40, every snapshot kept). One resumable state machine, run under tmux on the Mac, modelled
on ``scripts/style_pod.py`` (the second encoder's run): check the listed price -> create the pod
-> set it up -> upload the inputs one stream at a time, each file's SHA-256 checked on the pod ->
a 30-step smoke test that measures seconds per step and projects the spend -> train in tmux on the
pod (``python -m lab.voiceenc train --full``), restarting a dead process from its checkpoint at
most ``max_restarts`` times -> while it trains, bring each finished snapshot home, one throttled
stream, SHA-256 checked -> the last files home and checked -> delete the passages, models and
checkpoint on the pod and check the deletion -> terminate the pod -> check through the API that no
pod is left and the spend rate is $0/h. If a projection passes the cap, or the pod misbehaves, the
run stops: what exists comes home, then the pod is terminated (the owner's one authorised
termination), and the reason is logged.

Card: ``data/private/lab/owner/2026-12-05-voice-encoder-full/card.md``; settings
``lab.voice_encoder_full.pod``. State and log: ``logs/lab/voiceenc_pod/``. The RunPod key is read
from ``~/.config/runpod/token`` and never printed. Corpus text goes to the pod and is deleted there;
nothing here writes text into the repository.

Usage::

    python -m lab.voiceenc_pod run          # under tmux on the Mac; resumes from its state
    python -m lab.voiceenc_pod status       # state, spend and the API's view (no changes)
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import subprocess
import time
import urllib.request
from pathlib import Path

from lab import voiceenc as ve
from lab.paths import out
from metadata import config

LOGDIR = Path("logs/lab/voiceenc_pod")
STATE = LOGDIR / "state.json"
TOKEN = Path.home() / ".config/runpod/token"
UA = "bom-authorship-lab-pod/1.0 (github.com/lifehug/book-of-mormon-authorship)"
REPO = "https://github.com/lifehug/book-of-mormon-authorship.git"
R = "/workspace/repo"
NAME = "bom101-voice-full"
RUN = "data/corpus/lab/voice_encoder_full/run"
UPLOADS = [  # paths under the repo, the same on the Mac and on the pod
    "data/corpus/style_embed/v2/passages.bin",
    "data/corpus/style_embed/runs/style_v2/style.pt",
    "data/corpus/lab/voice_encoder/pairs/works.parquet",
    "data/corpus/lab/voice_encoder/pairs/pairs.parquet",
    "data/corpus/lab/voice_encoder_full/pairs/voice_rows.parquet",
]
FINAL = ["best.pt", "style.pt", "log.jsonl", "run.json"]  # besides every step_XXXXX.pt
SNAP = re.compile(r"^step_\d{5}\.pt$")


def pod_settings(cfg: dict) -> dict:
    return ve.settings(cfg, True)["pod"]


# ---------------------------------------------------------------- small helpers


def log(msg: str) -> None:
    line = f"{time.strftime('%F %T')} {msg}"
    print(line, flush=True)
    with out(LOGDIR / "watch.log").open("a") as f:
        f.write(line + "\n")


def save(s: dict) -> None:
    tmp = out(STATE.with_suffix(".tmp"))
    tmp.write_text(json.dumps(s, indent=1) + "\n")
    tmp.replace(STATE)


def _token() -> str:
    return TOKEN.read_text().strip()


def graphql(query: str) -> dict:
    req = urllib.request.Request(
        "https://api.runpod.io/graphql",
        method="POST",
        data=json.dumps({"query": query}).encode(),
        headers={
            "Authorization": f"Bearer {_token()}",
            "Content-Type": "application/json",
            "User-Agent": UA,
        },  # fmt: skip
    )
    with urllib.request.urlopen(req, timeout=60) as r:
        body = json.loads(r.read())
    if body.get("errors"):
        raise RuntimeError(f"RunPod API: {body['errors']}")
    return body["data"]


# RunPod's REST host (rest.runpod.io) stopped resolving by 2026-12-05; GraphQL does the same work.
def pod_create(p: dict) -> dict:
    q = ("mutation { podFindAndDeployOnDemand(input: {"
         f'cloudType: {p["cloud"]}, gpuCount: 1, gpuTypeId: "{p["gpu"]}", name: "{NAME}", '
         f'imageName: "{p["image"]}", containerDiskInGb: 40, volumeInGb: {p["volume_gb"]}, '
         'volumeMountPath: "/workspace", ports: "22/tcp", supportPublicIp: true, startSsh: true'
         "}) { id costPerHr machineId } }")  # fmt: skip
    return graphql(q)["podFindAndDeployOnDemand"]


def pod_get(pod: str) -> dict:
    q = (
        f'query {{ pod(input: {{podId: "{pod}"}}) {{ id desiredStatus costPerHr '
        "runtime { uptimeInSeconds ports { ip isIpPublic privatePort publicPort type } } } }"
    )
    return graphql(q)["pod"] or {}  # fmt: skip


def pod_ssh(pod: dict) -> tuple[str, int] | None:
    """The public address of the pod's port 22, once it has one."""
    for x in (pod.get("runtime") or {}).get("ports") or []:
        if x.get("privatePort") == 22 and x.get("isIpPublic"):
            return x["ip"], int(x["publicPort"])
    return None


def pod_terminate(pod: str) -> None:
    graphql(f'mutation {{ podTerminate(input: {{podId: "{pod}"}}) }}')


def pods() -> list[dict]:
    return graphql("query { myself { pods { id name desiredStatus costPerHr } } }")["myself"][
        "pods"
    ]


def account() -> dict:
    """Balance and the account's spend rate now ($/h)."""
    return graphql("query { myself { clientBalance currentSpendPerHr } }")["myself"]


def cloud_price(gpu: str, cloud: str) -> float | None:
    """The listed price of ``gpu`` on ``cloud`` (COMMUNITY or SECURE), or None if not offered."""
    k = "community" if cloud == "COMMUNITY" else "secure"
    d = graphql(f'query {{ gpuTypes(input: {{id: "{gpu}"}}) {{ id {k}Price {k}Cloud }} }}')
    g = d["gpuTypes"][0] if d.get("gpuTypes") else {}
    return g.get(f"{k}Price") if g.get(f"{k}Cloud") else None


def sh(cmd: list[str], timeout: int = 900) -> tuple[int, str]:
    try:
        p = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)
        return p.returncode, (p.stdout + p.stderr).strip()
    except subprocess.TimeoutExpired:
        return 124, "timeout"


def ssh_opts(s: dict) -> list[str]:
    return ["-p", str(s["port"]), "-o", "BatchMode=yes", "-o", "ConnectTimeout=30",
            "-o", "StrictHostKeyChecking=accept-new", "-o", "ServerAliveInterval=30",
            "-o", "ServerAliveCountMax=4", "-i", str(Path.home() / ".ssh/id_ed25519")]  # fmt: skip


def remote(s: dict, cmd: str, timeout: int = 900) -> tuple[int, str]:
    return sh(["ssh", *ssh_opts(s), f"root@{s['ip']}", cmd], timeout)


def rsync(s: dict, src: str, dst: str, bw: int, timeout: int = 14400) -> tuple[int, str]:
    """One rsync stream, throttled to ``bw`` KB/s; ``scripts/net_guard.sh`` pauses it while the
    Mac's network loses packets (the owner's remote control)."""
    e = "ssh " + " ".join(ssh_opts(s))
    cmd = ["rsync", "-t", "--partial", "--timeout=120", f"--bwlimit={bw}", "-e", e, src, dst]
    p = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    g = subprocess.Popen(["bash", "scripts/net_guard.sh", f"rsync.*{s['ip']}"],
                         stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)  # fmt: skip
    try:
        o, _ = p.communicate(timeout=timeout)
        return p.returncode, (o or "").strip()
    except subprocess.TimeoutExpired:
        p.kill()
        return 124, "timeout"
    finally:
        g.poll()


def sha(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for b in iter(lambda: f.read(1 << 22), b""):
            h.update(b)
    return h.hexdigest()


def remote_sha(s: dict, rel: str) -> str | None:
    rc, o = remote(s, f"sha256sum {R}/{rel}", 600)
    return o.split()[0] if rc == 0 and o else None


def spend(s: dict) -> float:
    """Pod price times uptime so far (the card's measure)."""
    if not s.get("created"):
        return 0.0
    end = s.get("terminated") or time.time()
    return s["price"] * (end - s["created"]) / 3600


def snapshot_names(steps: int, every: int) -> list[str]:
    """Every snapshot the run writes: each ``every`` steps and the last step."""
    xs = list(range(every, steps + 1, every))
    if not xs or xs[-1] != steps:
        xs.append(steps)
    return [f"step_{x:05d}.pt" for x in xs]


def projection(spent: float, price: float, steps_left: int, sec_per_step: float,
               files_left: int, sec_per_file: float, tail_hours: float = 0.4) -> float:  # fmt: skip
    """Projected total spend: what is spent, the training still to run, the snapshots still to
    bring home beyond what training time covers (they come home while it runs), and a tail for the
    last files, deletion and termination."""
    train_h = steps_left * sec_per_step / 3600
    fetch_h = files_left * sec_per_file / 3600
    return spent + price * (max(train_h, fetch_h) + tail_hours)


def over_cap(s: dict, proj: float, p: dict) -> bool:
    """True when ``proj`` passes the stopping cap (none when ``cap_usd`` is null: owner,
    2026-12-05, "it can go over 40 cap just finish"). Passing ``warn_usd`` (the account's spend
    limit) or the balance never stops the run; it is logged once, loudly, for the owner."""
    limit = min(x for x in (p.get("warn_usd"), s.get("balance_before")) if x is not None) if (
        p.get("warn_usd") or s.get("balance_before")) else None  # fmt: skip
    if limit is not None and proj > limit and not s.get("warned"):
        s["warned"] = True
        log(f"WARNING FUNDS: projected ${proj:.2f} passes ${limit:.2f} (spend limit or balance); "
            "the pod could be stopped by RunPod; tell the owner now")  # fmt: skip
    return p.get("cap_usd") is not None and proj > p["cap_usd"]


# ---------------------------------------------------------------- the phases


def create(s: dict, p: dict) -> bool:
    price = cloud_price(p["gpu"], p["cloud"])
    if price is None or price > p["max_price"]:
        log(f"no {p['cloud']} {p['gpu']} at or under ${p['max_price']}/h (offered: {price}); "
            "no pod created. Report to the owner (no other cloud or GPU).")  # fmt: skip
        s["phase"] = "failed"
        return False
    s["create_tries"] = s.get("create_tries", 0) + 1
    if s["create_tries"] > 60:  # an hour of one-a-minute tries while no machine is free
        log("pod creation failed 60 times (no machine free?); no pod; report")
        s["phase"] = "failed"
        return False
    save(s)
    mine = [x for x in pods() if x.get("name") == NAME]  # a create that timed out but succeeded
    pod = mine[0] if mine else pod_create(p)
    s["pod"], s["created"] = pod["id"], time.time()
    s["price"] = float(pod.get("costPerHr") or price)
    save(s)
    if s["price"] > p["max_price"]:
        log(f"pod {s['pod']} came up at ${s['price']}/h, over ${p['max_price']}: terminating")
        terminate(s)
        s["phase"] = "failed"
        return False
    log(f"pod {s['pod']} created: {p['cloud']} {p['gpu']}, ${s['price']}/h")
    s["phase"] = "setup"
    return True


def wait_ssh(s: dict) -> bool:
    for _ in range(45):
        addr = pod_ssh(pod_get(s["pod"]))
        if addr:
            s["ip"], s["port"] = addr
            if remote(s, "echo ok", 60)[0] == 0:
                save(s)
                return True
        time.sleep(20)
    return False


def setup(s: dict) -> bool:
    if not wait_ssh(s):
        log("pod not reachable over SSH after 15 minutes")
        return stop(s, "unreachable")
    dirs = " ".join(sorted({f"{R}/{Path(u).parent}" for u in UPLOADS}))
    for c in ["apt-get update -qq && apt-get install -y -qq rsync tmux > /dev/null",
              f"git clone -q {REPO} {R} || (cd {R} && git pull -q)",
              "pip install -q 'pyarrow<18' tokenizers pyyaml scipy",
              f"mkdir -p {dirs} && nvidia-smi --query-gpu=name,memory.total --format=csv",
              ]:  # fmt: skip
        rc, o = remote(s, c, 1800)
        if rc != 0:
            log(f"setup failed on `{c[:60]}`: {o[-300:]}")
            return stop(s, "setup failed")
    log(f"set up: {o.splitlines()[-1] if o else ''}")
    s["phase"] = "upload"
    return True


def upload(s: dict, p: dict) -> bool:
    done = set(s.setdefault("uploaded", []))
    for rel in UPLOADS:
        if rel in done:
            continue
        t0 = time.time()
        rc, o = rsync(s, rel, f"root@{s['ip']}:{R}/{rel}", p["bwlimit_kb"])
        if rc != 0 or remote_sha(s, rel) != sha(Path(rel)):
            log(f"upload of {rel} not verified (rc {rc} {o[-200:]}); retrying")
            return True
        mb = Path(rel).stat().st_size / 1e6
        log(f"uploaded {rel} ({mb:,.0f} MB, {mb / max(1, time.time() - t0):.1f} MB/s), SHA-256 ok")
        s["uploaded"].append(rel)
        save(s)
    s["phase"] = "smoke"
    return True


def smoke(s: dict, cfg: dict) -> bool:
    rc, o = remote(s, f"cd {R} && git pull -q && python -m lab.voiceenc trial --full --steps 30",
                   3600)  # fmt: skip
    line = [x for x in o.splitlines() if x.startswith("{") and "sec_per_step_median" in x]
    if rc != 0 or not line:
        log(f"smoke test failed: {o[-600:]}")
        return stop(s, "smoke test failed")
    t = json.loads(line[-1])
    v = ve.settings(cfg, True)
    sec = t["sec_per_step_median"]
    proj = projection(spend(s), s["price"], v["steps"], sec, 0, 0, tail_hours=0.6)
    s["sec_per_step_trial"], s["projection_at_start"] = sec, round(proj, 2)
    log(f"smoke test passed: {sec} s a step at 64 authors; projected total ${proj:.2f}")
    if over_cap(s, proj, pod_settings(cfg)):
        return stop(s, f"projected ${proj:.2f} passes the cap")
    remote(s, f"rm -rf {R}/data/corpus/lab/voice_encoder_full/trial_64")
    start(s)
    s["phase"], s["restarts"], s["train_started"] = "train", 0, time.time()
    log("training started (20,000 steps of 64 authors)")
    return True


def start(s: dict) -> None:
    cmd = "python -m lab.voiceenc train --full 2>&1 | tee -a /workspace/train.out"
    remote(s, f"cd {R} && tmux new-session -d -s train '{cmd}'")


def fetch_one(s: dict, name: str, bw: int) -> bool:
    """One file of the run home and checked; True when verified."""
    rel = f"{RUN}/{name}"
    dst = out(Path(rel))
    t0 = time.time()
    rc, o = rsync(s, f"root@{s['ip']}:{R}/{rel}", str(dst), bw)
    want = remote_sha(s, rel)
    if rc != 0 or want is None or sha(dst) != want:
        log(f"fetch of {name} not verified (rc {rc} {o[-160:]}); will retry")
        return False
    s.setdefault("home", {})[name] = want
    if dst.stat().st_size > 5e8:
        s["sec_per_file"] = round(time.time() - t0, 1)
    save(s)
    return True


def remote_files(s: dict) -> list[str]:
    rc, o = remote(s, f"ls {R}/{RUN} 2>/dev/null")
    return o.split() if rc == 0 else []


def train_poll(s: dict, cfg: dict) -> bool:
    v, p = ve.settings(cfg, True), pod_settings(cfg)
    rc, o = remote(s, f"tail -n 400 {R}/{RUN}/log.jsonl 2>/dev/null | grep '\"sec\"' | tail -n 1; "
                      f"ls {R}/{RUN}/style.pt 2>/dev/null; "
                      "tmux has-session -t train 2>/dev/null && echo ALIVE")  # fmt: skip
    if rc not in (0, 1, 2):
        s["poll_fail"] = s.get("poll_fail", 0) + 1
        log(f"poll failed ({s['poll_fail']}): {o[-200:]}")
        if s["poll_fail"] >= 15:  # half an hour unreachable: reclaimed or broken
            return stop(s, "pod unreachable for 30 minutes")
        time.sleep(p["poll_seconds"])
        return True
    s["poll_fail"] = 0
    last = {}
    for x in o.splitlines():
        if x.startswith("{"):
            last = json.loads(x)
    if last:
        s["last_step"] = last["step"]
        ref = s.get("rate_ref")
        if not ref or last["step"] < ref[1]:
            s["rate_ref"] = [time.time(), last["step"]]
        elif last["step"] - ref[1] >= 100:  # seconds a step between two polls, restarts included
            s["sec_per_step"] = (time.time() - ref[0]) / (last["step"] - ref[1])
    names = snapshot_names(v["steps"], v["validate_every"])
    have = set(remote_files(s))
    fetched = 0
    for n in names:  # finished snapshots home while training runs, a few per poll
        if fetched < 4 and n in have and n not in s.get("home", {}):
            fetched += fetch_one(s, n, p["bwlimit_kb"])
    left = sum(n not in s.get("home", {}) for n in names)
    sps = s.get("sec_per_step") or s["sec_per_step_trial"]
    steps_left = v["steps"] - s.get("last_step", 0)
    sec_file = s.get("sec_per_file", 1.2e9 / (p["bwlimit_kb"] * 1e3) + 20)
    proj = projection(spend(s), s["price"], steps_left, sps, left, sec_file)
    s["projection"] = round(proj, 2)
    if time.time() - s.get("reported", 0) > 1800:
        s["reported"] = time.time()
        log(
            f"step {s.get('last_step', 0):,}/{v['steps']:,}, {sps:.2f} s a step, "
            f"{len(s.get('home', {}))} files home, spent ${spend(s):.2f}, projected ${proj:.2f}"
        )
    if over_cap(s, proj, p):
        return stop(s, f"projected ${proj:.2f} passes the ${p['cap_usd']} cap")
    if f"{R}/{RUN}/style.pt" in o:
        s["phase"] = "fetch"
        log(f"training finished at step {s.get('last_step')}; bringing the rest home")
    elif "ALIVE" not in o:
        if s["restarts"] >= p["max_restarts"]:
            return stop(s, "training died too often")
        s["restarts"] += 1
        start(s)
        log(f"training process gone; restarted from its checkpoint ({s['restarts']})")
    save(s)
    if not fetched:
        time.sleep(p["poll_seconds"])
    return True


def fetch(s: dict, cfg: dict) -> bool:
    """Everything the run wrote, home and checked (snapshots, then the final files that exist)."""
    p = pod_settings(cfg)
    have = remote_files(s)
    names = [n for n in have if SNAP.match(n)] + [n for n in FINAL if n in have]
    for n in names:
        if n in s.get("home", {}) and n not in ("best.pt", "log.jsonl", "run.json", "style.pt"):
            continue
        if not fetch_one(s, n, p["bwlimit_kb"]):
            return True
    log(f"all {len(names)} files home and verified")
    s["phase"] = "cleanup"
    return True


def stop(s: dict, why: str) -> bool:
    """Stop early: whatever finished comes home (checked), then the pod goes."""
    log(f"STOPPING: {why}")
    s["stopped_because"] = why
    if s.get("ip"):
        remote(s, "tmux kill-session -t train 2>/dev/null")
        s["phase"] = "fetch_then_cleanup"
    else:
        s["phase"] = "cleanup"
    save(s)
    return True


def cleanup(s: dict) -> bool:
    if s.get("ip"):
        remote(s, f"tmux kill-server 2>/dev/null; rm -rf {R}/data/corpus /workspace/train.out")
        rc, o = remote(s, f"ls {R}/data/corpus 2>/dev/null | wc -l; "
                          "find /workspace -name 'passages.*' -o -name '*.pt' | wc -l")  # fmt: skip
        if rc != 0 or o.split() != ["0", "0"]:
            log(f"deletion on the pod not confirmed ({o[-200:]}); retrying")
            s["cleanup_tries"] = s.get("cleanup_tries", 0) + 1
            if s["cleanup_tries"] < 5:
                time.sleep(30)
                return True
        else:
            log("passages, models and checkpoint deleted on the pod (checked)")
    terminate(s)
    s["phase"] = "verify"
    return True


def terminate(s: dict) -> None:
    if s.get("pod"):
        pod_terminate(s["pod"])
        s["terminated"] = time.time()
        log(f"pod {s['pod']} terminated; spend ${spend(s):.2f} (price x uptime)")
        save(s)


def verify(s: dict) -> bool:
    acc = account()
    left = [x.get("id") for x in pods()]
    log(f"API: pods {left}; spend rate ${acc['currentSpendPerHr']}/h; "
        f"balance ${acc['clientBalance']:.2f}")  # fmt: skip
    s["after"] = {"pods": left, "spend_per_hr": acc["currentSpendPerHr"],
                  "balance": acc["clientBalance"]}  # fmt: skip
    if left or float(acc["currentSpendPerHr"]) > 0:
        time.sleep(60)
        s["verify_tries"] = s.get("verify_tries", 0) + 1
        return s["verify_tries"] < 10
    s["phase"] = "done"
    return False


def step(s: dict, cfg: dict) -> bool:
    ph = s["phase"]
    p = pod_settings(cfg)
    if s.get("pod") and ph in ("setup", "upload", "smoke") and over_cap(s, spend(s), p):
        return stop(s, "cap reached before training")
    if ph == "create":
        return create(s, p)
    if ph == "setup":
        return setup(s)
    if ph == "upload":
        return upload(s, p)
    if ph == "smoke":
        return smoke(s, cfg)
    if ph == "train":
        return train_poll(s, cfg)
    if ph in ("fetch", "fetch_then_cleanup"):
        return fetch(s, cfg)
    if ph == "cleanup":
        return cleanup(s)
    if ph == "verify":
        return verify(s)
    return False


def run() -> int:
    cfg = config.load()
    s = json.loads(STATE.read_text()) if STATE.exists() else {"phase": "create"}
    if "balance_before" not in s:
        s["balance_before"] = account()["clientBalance"]
        save(s)
    while s["phase"] not in ("done", "failed"):
        try:
            if not step(s, cfg):
                break
            save(s)
        except Exception as e:  # noqa: BLE001 -- a transient API or network failure; retry
            log(f"error in {s['phase']}: {type(e).__name__}: {e}; retrying in 60 s")
            time.sleep(60)
    save(s)
    log(f"driver ends in phase {s['phase']}; spend ${spend(s):.2f}")
    return 0


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n", 1)[0])
    ap.add_argument("cmd", choices=["run", "status"])
    a = ap.parse_args(argv)
    if a.cmd == "run":
        return run()
    s = json.loads(STATE.read_text()) if STATE.exists() else {}
    print(json.dumps({k: s.get(k) for k in ("phase", "pod", "price", "last_step", "projection",
                                             "stopped_because")}, indent=1))  # fmt: skip
    print(f"spend ${spend(s):.2f}; files home {len(s.get('home', {}))}; account {account()}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
