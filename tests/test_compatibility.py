import pytest

from mongo_aggro import (
    MONGODB_7_STAGES,
    MONGODB_8_STAGES,
    QueryStats,
    ShardedDataDistribution,
    supports_stage,
)


def test_version_stage_sets_capture_release_additions() -> None:
    assert "$queryStats" in MONGODB_7_STAGES
    assert "$rankFusion" not in MONGODB_7_STAGES
    assert "$rankFusion" in MONGODB_8_STAGES
    assert "$shardedDataDistribution" in MONGODB_8_STAGES


def test_supports_stage_rejects_unknown_versions() -> None:
    assert supports_stage("$match", 7)
    assert supports_stage("$querySettings", 8)
    with pytest.raises(ValueError, match="version must be 7 or 8"):
        supports_stage("$match", 9)


def test_new_metadata_stages_serialize() -> None:
    assert QueryStats().model_dump() == {"$queryStats": {}}
    assert ShardedDataDistribution().model_dump() == {
        "$shardedDataDistribution": {}
    }
