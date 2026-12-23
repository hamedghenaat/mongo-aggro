"""Miscellaneous MongoDB aggregation pipeline stages.

This module contains less commonly used stages:
ListClusterCatalog, QuerySettings, QueryStats, and
ShardedDataDistribution.
"""

from typing import Any

from pydantic import BaseModel, ConfigDict, Field


class ListClusterCatalog(BaseModel):
    """
    $listClusterCatalog stage - lists collections in a cluster.

    Example:
        >>> ListClusterCatalog().model_dump()
        {"$listClusterCatalog": {}}
    """

    model_config = ConfigDict(populate_by_name=True, extra="forbid")

    def model_dump(self, **kwargs: Any) -> dict[str, Any]:
        return {"$listClusterCatalog": {}}


class QuerySettings(BaseModel):
    """
    $querySettings stage - returns query settings (MongoDB 8.0+).

    Example:
        >>> QuerySettings().model_dump()
        {"$querySettings": {}}
    """

    model_config = ConfigDict(populate_by_name=True, extra="forbid")

    show_debug_query_shape: bool | None = Field(
        default=None,
        serialization_alias="showDebugQueryShape",
        description="Include the debug query shape in the output",
    )

    def model_dump(self, **kwargs: Any) -> dict[str, Any]:
        result: dict[str, Any] = {}
        if self.show_debug_query_shape is not None:
            result["showDebugQueryShape"] = self.show_debug_query_shape
        return {"$querySettings": result}


class QueryStats(BaseModel):
    """$queryStats stage, available in MongoDB 7.0 and later."""

    model_config = ConfigDict(populate_by_name=True, extra="forbid")

    transform_identifiers: bool | None = Field(
        default=None,
        serialization_alias="transformIdentifiers",
        description="Transform query shape identifiers in the output",
    )

    def model_dump(self, **kwargs: Any) -> dict[str, Any]:
        result: dict[str, Any] = {}
        if self.transform_identifiers is not None:
            result["transformIdentifiers"] = self.transform_identifiers
        return {"$queryStats": result}


class ShardedDataDistribution(BaseModel):
    """$shardedDataDistribution stage for sharded collections."""

    model_config = ConfigDict(populate_by_name=True, extra="forbid")

    def model_dump(self, **kwargs: Any) -> dict[str, Any]:
        return {"$shardedDataDistribution": {}}


__all__ = [
    "ListClusterCatalog",
    "QuerySettings",
    "QueryStats",
    "ShardedDataDistribution",
]
