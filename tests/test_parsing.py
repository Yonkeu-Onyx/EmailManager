from inbox_brief.models import Category
from inbox_brief.providers.base import parse_response


def test_valid_answer_is_parsed():
    result = parse_response('{"category": "Important", "summary": "Your bill is due Friday."}')
    assert result.category == Category.IMPORTANT
    assert result.text == "Your bill is due Friday."


def test_unknown_category_falls_back_to_other():
    result = parse_response('{"category": "Spaceships", "summary": "Hello."}')
    assert result.category == Category.OTHER
    assert result.text == "Hello."


def test_invalid_json_falls_back_safely():
    result = parse_response("this is not json")
    assert result.category == Category.OTHER


def test_json_that_is_not_an_object_falls_back_safely():
    result = parse_response("[1, 2, 3]")
    assert result.category == Category.OTHER


def test_missing_summary_gets_placeholder():
    result = parse_response('{"category": "Marketing"}')
    assert result.category == Category.MARKETING
    assert result.text == "(no summary)"
