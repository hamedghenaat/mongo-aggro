from mongo_aggro import (
    ElemMatchProjectionOperator,
    MetaProjection,
    MetaProjectionOperator,
    SliceProjectionOperator,
)


def test_projection_operators_serialize_for_find() -> None:
    assert ElemMatchProjectionOperator({"score": {"$gte": 80}}).model_dump() == {
        "$elemMatch": {"score": {"$gte": 80}}
    }
    assert MetaProjectionOperator("textScore").model_dump() == {
        "$meta": "textScore"
    }
    assert SliceProjectionOperator([-10, 5]).model_dump() == {
        "$slice": [-10, 5]
    }


def test_projection_alias_is_the_explicit_operator_class() -> None:
    assert MetaProjection is MetaProjectionOperator
