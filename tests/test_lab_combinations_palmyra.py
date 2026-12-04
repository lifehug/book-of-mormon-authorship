from lab.combinations_palmyra import issue_date, repeats, score_of


def test_issue_date_reads_the_file_name():
    assert issue_date("PALMYRA_FREEMAN_10_Nov_1829.pdf") == "1829-11-10"
    assert issue_date("PALMYRA_FREEMAN_1_Dec_1829_-_Copy.pdf") == "1829-12-01"
    assert issue_date("notes.pdf") is None


def test_a_page_scanned_twice_counts_once():
    a = "the masons met in the lodge and swore their oaths in secret that night " * 3
    b = "a sale of land at the court house on tuesday next by order of the court " * 3
    a2 = a.replace("night", "nigbt", 1)  # the same page, read again with one OCR slip
    assert repeats([a, b, a2], 8, 0.5) == [2]
    assert repeats([a, b], 8, 0.5) == []


def test_score_counts_labels_by_issue_year_and_vogel_item():
    cnt = {"issues": [
        {"issue": "PALMYRA_FREEMAN_10_Nov_1829", "date": "1829-11-10", "pages": 4,
         "repeated_pages": [], "words": 500_000, "uses": 2, "mason_words": 9},
        {"issue": "PALMYRA_FREEMAN_3_Feb_1829", "date": "1829-02-03", "pages": 4,
         "repeated_pages": [], "words": 500_000, "uses": 1, "mason_words": 1}]}  # fmt: skip
    ans = {"palmyra|PALMYRA_FREEMAN_10_Nov_1829|1|0": "freemasonry",
           "palmyra|PALMYRA_FREEMAN_10_Nov_1829|2|0": "political",
           "palmyra|PALMYRA_FREEMAN_3_Feb_1829|0|0": None}  # fmt: skip
    res = score_of(cnt, ans)
    y = res["by_year"]["1829"]
    assert y["uses"] == 3 and y["per_million_words"] == 3.0
    assert y["labels"] == {"freemasonry": 1, "political": 1, "unparsed": 1}
    assert y["freemasonry_share"] == round(1 / 3, 4)
    v = {(x["paper"], x["date"]): x for x in res["vogel_1989"]}
    assert v[("Palmyra Freeman", "1829-11-10")]["held"]
    assert v[("Palmyra Freeman", "1829-11-10")]["labels"] == ["freemasonry", "political"]
    assert not v[("Wayne Sentinel", "1828-07-18")]["held"]
