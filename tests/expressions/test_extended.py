import pytest

from mongo_aggro import (
    FunctionExpr,
    MetaExpr,
    ToHashedIndexKeyExpr,
    ToUUIDExpr,
    TsIncrementExpr,
    ZipExpr,
)


@pytest.mark.parametrize(
    ("operator", "value", "expected"),
    [
        (ToUUIDExpr, "$identifier", {"$toUUID": "$identifier"}),
        (
            ToHashedIndexKeyExpr,
            "$identifier",
            {"$toHashedIndexKey": "$identifier"},
        ),
        (MetaExpr, "textScore", {"$meta": "textScore"}),
        (TsIncrementExpr, "$timestamp", {"$tsIncrement": "$timestamp"}),
        (
            ZipExpr,
            {"inputs": ["$a", "$b"]},
            {"$zip": {"inputs": ["$a", "$b"]}},
        ),
    ],
)
def test_extended_expressions_serialize(operator, value, expected) -> None:
    assert operator(value).model_dump() == expected


def test_function_expression_preserves_named_operands() -> None:
    expression = FunctionExpr(
        body="function(value) { return value + 1; }",
        args=["$value"],
        lang="js",
    )
    assert expression.model_dump() == {
        "$function": {
            "body": "function(value) { return value + 1; }",
            "args": ["$value"],
            "lang": "js",
        }
    }
