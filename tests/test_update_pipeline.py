import pytest

from mongo_aggro import (
    AddFields,
    AggregationPipeline,
    Match,
    Set,
    UpdatePipeline,
)


def test_update_pipeline_accepts_only_update_stages() -> None:
    pipeline = UpdatePipeline([Set(fields={"status": "active"})])
    pipeline.add_stage(AddFields(fields={"updated": True}))
    assert pipeline.to_list() == [
        {"$set": {"status": "active"}},
        {"$addFields": {"updated": True}},
    ]


def test_aggregation_pipeline_is_the_named_general_pipeline() -> None:
    assert AggregationPipeline is not UpdatePipeline
    assert AggregationPipeline([Match(query={"active": True})]).to_list() == [
        {"$match": {"active": True}}
    ]


def test_update_pipeline_rejects_aggregation_only_stages() -> None:
    with pytest.raises(ValueError, match=r"\$match"):
        UpdatePipeline([Match(query={"status": "active"})])


def test_update_pipeline_validates_raw_stages() -> None:
    pipeline = UpdatePipeline()
    with pytest.raises(ValueError, match=r"\$group"):
        pipeline.extend_raw([{"$group": {"_id": "$kind"}}])
