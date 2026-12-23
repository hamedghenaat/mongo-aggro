"""Miscellaneous MongoDB aggregation pipeline stages.

This module contains less commonly used stages:
ListClusterCatalog, QuerySettings, QueryStats, and
ShardedDataDistribution.
"""

from typing import Any

from pydantic import BaseModel, ConfigDict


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

    def model_dump(self, **kwargs: Any) -> dict[str, Any]:
        return {"$querySettings": {}}


class QueryStats(BaseModel):
    """$queryStats stage, available in MongoDB 7.0 and later."""

    model_config = ConfigDict(populate_by_name=True, extra="forbid")

    def model_dump(self, **kwargs: Any) -> dict[str, Any]:
        return {"$queryStats": {}}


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
