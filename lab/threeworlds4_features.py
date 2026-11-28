"""BOM-109 fourth design: period vocabulary added to the third design's markers (D6).

Written 2026-11-28, before any answer of the fourth design existed. The third design's feature
table (``lab.threeworlds3_features``: label, topic, kind, markers, provenance) is used unchanged;
this module only lists **added** marker words, which find further mentions in every text, the
Book of Mormon included. They are kept apart from the third design's markers so that the third
design's mention samples (and their answers) stay exactly as they were: the added words are
searched separately and their mentions fill the places a feature's sample has left (see
``lab.threeworlds4.vocab_mentions``).

Why these words: the third design's known-text check missed on features the texts state in
words the markers did not hold (BOM-109 diagnosis, 2026-11-28): Spanish-American terms the
English chroniclers and their translators kept (*cue* for a temple pyramid, *canoa*, *piragua*,
*metl*, *gallina*), English periphrases ("fowls of the country", "Indian fowl", "game at ball"),
and the wording of bloodletting in Clavigero, Solis, Robertson and the new sources ("draw
blood", "let their blood", "offering their blood"). Marker syntax as in the second design:
words joined by ``_`` or ``-`` are a phrase; a trailing ``_`` matches lower case only.
"""

from __future__ import annotations

from lab.threeworlds3_features import FEATURES

# feature -> added marker words (none of them is a marker of the third design)
ADDED_MARKERS: dict[str, str] = {
    "pyramids": "cue cues temple-mound temple-mounds",
    "turkeys": "fowls_of_the_country fowl_of_the_country fowls_of_this_country country_fowls "
    "indian_fowl indian_fowls indian_cock indian_cocks indian_hen indian_hens gallina gallinas "
    "huexolotl totolin guajolote guajolotes",
    "canoes": "canoa canoas piragua piraguas",
    "maguey_pulque": "metl aloe aloes",
    "bloodletting": "draw_blood draws_blood drawn_blood let_their_blood letting_their_blood "
    "offering_their_blood offered_their_blood draw_his_own_blood drew_his_own_blood "
    "drawing_his_own_blood pierce_their piercing_their "
    "blood_from_their bled_themselves",
    "ball_game": "game_at_ball games_at_ball play_at_ball played_at_ball playing_at_ball "
    "ball-play play_ball played_ball playing_ball ball_games ballgame ballgames ball_player "
    "ball_players",
}

# a word that names the feature only in a Mexican context: it counts as a hit only with a word
# of the ``near`` pattern (config ``lab.three_worlds4.marker_context``) within the window
CONTEXT_WORDS: dict[str, tuple[str, ...]] = {"maguey_pulque": ("aloe", "aloes")}


def added_table() -> dict[str, tuple[str, str, str, str, tuple[str, ...]]]:
    """A feature table shaped like the third design's, holding only the added markers (for the
    second design's marker search)."""
    return {fid: (FEATURES[fid][0], FEATURES[fid][1], FEATURES[fid][2], words, FEATURES[fid][4])
            for fid, words in ADDED_MARKERS.items()}  # fmt: skip
