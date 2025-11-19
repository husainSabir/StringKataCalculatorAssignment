import pytest
from StringCalculator import add


def test_empty_string_returns_0():
    assert add("") == 0


def test_single_number_returns_value():
    assert add("5") == 5
    assert add("42") == 42


def test_two_numbers_comma_separated():
    assert add("1,2") == 3
    assert add("10,20") == 30


def test_many_numbers():
    assert add("1,2,3,4,5") == 15


def test_newline_and_comma_mix():
    assert add("1\n2,3") == 6


def test_custom_single_char_delimiter():
    assert add("//;\n1;2;3") == 6
    assert add("//|\n2|3") == 5


def test_negative_numbers_throw_exception():
    with pytest.raises(ValueError) as excinfo:
        add("1,-2,3,-4")

    msg = str(excinfo.value)
    assert "negatives not allowed" in msg
    assert "-2" in msg
    assert "-4" in msg


def test_ignore_numbers_greater_than_1000():
    assert add("2,1001") == 2
    assert add("1000,2") == 1002   # 1000 is allowed


def test_delimiter_of_any_length():
    assert add("//[***]\n1***2***3") == 6


def test_multiple_single_char_delimiters():
    assert add("//[*][%]\n1*2%3") == 6


def test_multiple_multi_char_delimiters():
    assert add("//[***][%%]\n1***2%%3") == 6


def test_mixed_delimiters_and_newline():
    assert add("//[***]\n1***2\n3") == 6


def test_trailing_delimiters_safe():
    assert add("1,2,") == 3
