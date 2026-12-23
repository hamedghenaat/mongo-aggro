"""MongoDB stage availability for the supported server versions."""

from typing import Final

MONGODB_7_STAGES: Final[frozenset[str]] = frozenset(
    {
        "$addFields",
        "$bucket",
        "$bucketAuto",
        "$changeStream",
        "$changeStreamSplitLargeEvent",
        "$collStats",
        "$count",
        "$currentOp",
        "$densify",
        "$documents",
        "$facet",
        "$fill",
        "$geoNear",
        "$graphLookup",
        "$group",
        "$indexStats",
        "$limit",
        "$listClusterCatalog",
        "$listLocalSessions",
        "$listSampledQueries",
        "$listSearchIndexes",
        "$listSessions",
        "$lookup",
        "$match",
        "$merge",
        "$out",
        "$planCacheStats",
        "$project",
        "$queryStats",
        "$redact",
        "$replaceRoot",
        "$replaceWith",
        "$sample",
        "$search",
        "$searchMeta",
        "$shardedDataDistribution",
        "$set",
        "$setWindowFields",
        "$skip",
        "$sort",
        "$sortByCount",
        "$unionWith",
        "$unset",
        "$unwind",
        "$vectorSearch",
    }
)

MONGODB_8_STAGES: Final[frozenset[str]] = MONGODB_7_STAGES | frozenset(
    {"$querySettings", "$rankFusion"}
)

SUPPORTED_MONGODB_VERSIONS: Final[tuple[int, ...]] = (7, 8)


def supports_stage(stage: str, version: int) -> bool:
    """Return whether a stage is documented for a MongoDB major version."""
    if version == 7:
        return stage in MONGODB_7_STAGES
    if version == 8:
        return stage in MONGODB_8_STAGES
    raise ValueError("MongoDB version must be 7 or 8")


__all__ = [
    "MONGODB_7_STAGES",
    "MONGODB_8_STAGES",
    "SUPPORTED_MONGODB_VERSIONS",
    "supports_stage",
]
