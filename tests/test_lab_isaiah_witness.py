"""BOM-122 ancient witnesses: reading the answers, the witnesses' verse marks, the order check."""

from lab.isaiah_witness import (
    brenton_verses,
    english_ref,
    kappa,
    longest_in_order,
    miller_verses,
    parse,
)


def test_parse_takes_the_first_word():
    assert parse("SECOND  the scroll adds it") == "SECOND"
    assert parse("kjv. no such word") == "KJV"
    assert parse("Neither: cannot tell") == "NEITHER"
    assert parse("The passage sides with...") is None


def test_hebrew_numbering_of_chapter_nine_is_mapped():
    assert english_ref((8, 23)) == (9, 1)
    assert english_ref((9, 2)) == (9, 3)
    assert english_ref((48, 11)) == (48, 11)


def test_miller_marks_set_chapter_and_verse():
    html = (
        "<p>(Chapter 48:1) Hear this, O house of Jacob (2.) because from the holy city 12. "
        "they are called (3) The beginning things</p>"
        "<p>Column XX Isa 48:3 to 49:1 (Chapter 49:1) Listen O islands (2) and he made</p>"
    )
    v = miller_verses(html)
    assert v[(48, 1)] == "Hear this, O house of Jacob"
    assert v[(48, 2)].startswith("because from the holy city")
    assert v[(49, 2)] == "and he made"


def test_brenton_lines_by_number():
    raw = "ISA 9:2 Thou hast multiplied\nISA 48:11 For mine own sake\nGEN 1:1 In the"
    v = brenton_verses(raw)
    assert v == {(9, 3): "Thou hast multiplied", (48, 11): "For mine own sake"}


def test_longest_in_order_drops_the_stray():
    assert longest_in_order([0, 10, 500, 20, 30]) == {0, 1, 3, 4}


def test_kappa():
    assert kappa([True, False, True, False], [True, False, True, False]) == 1.0
    assert kappa([], []) is None
