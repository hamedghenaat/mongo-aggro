import pytest

from mongo_aggro import F, S, V, serialize_value


def test_variable_alias_serializes_with_two_dollar_prefixes() -> None:
    assert str(V("item")) == "$$item"
    assert str(V("$$item")) == "$$item"
    assert serialize_value(V("item")) == "$$item"


def test_system_variables_are_named_constants() -> None:
    assert str(S.ROOT) == "$$ROOT"
    assert str(S.REMOVE) == "$$REMOVE"


def test_variable_rejects_field_paths_and_empty_names() -> None:
    with pytest.raises(ValueError):
        V("$item")
    with pytest.raises(ValueError):
        V("")


def test_variables_can_be_nested_in_expression_values() -> None:
    assert serialize_value({"value": F("name"), "variable": V("item")}) == {
        "value": "$name",
        "variable": "$$item",
    }
