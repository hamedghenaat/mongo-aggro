import pytest

from mongo_aggro import (
    AddToSetUpdateOperator,
    IncUpdateOperator,
    SetUpdate,
    SetUpdateOperator,
    UnsetUpdateOperator,
)


@pytest.mark.parametrize(
    ("operator", "value", "expected"),
    [
        (
            SetUpdateOperator,
            {"status": "active"},
            {"$set": {"status": "active"}},
        ),
        (IncUpdateOperator, {"attempts": 1}, {"$inc": {"attempts": 1}}),
        (
            AddToSetUpdateOperator,
            {"tags": "mongodb"},
            {"$addToSet": {"tags": "mongodb"}},
        ),
        (UnsetUpdateOperator, {"legacy": ""}, {"$unset": {"legacy": ""}}),
    ],
)
def test_update_modifiers_serialize(operator, value, expected) -> None:
    assert operator(value).model_dump() == expected


def test_update_alias_is_the_explicit_operator_class() -> None:
    assert SetUpdate is SetUpdateOperator
