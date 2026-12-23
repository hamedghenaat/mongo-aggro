"""Projection operators used by MongoDB find commands."""

from typing import Any

from pydantic import BaseModel, ConfigDict, model_serializer


class ProjectionOperator(BaseModel):
    """Base model for a find projection operator."""

    model_config = ConfigDict(arbitrary_types_allowed=True, extra="forbid")
    value: Any = None

    def __init__(self, value: Any = None, **kwargs: Any) -> None:
        if kwargs:
            if value is not None:
                raise TypeError("use a positional value or named fields")
            value = kwargs
        super().__init__(value=value)


class ElemMatchProjectionOperator(ProjectionOperator):
    """Project the first array element matching a query."""

    @model_serializer
    def serialize(self) -> dict[str, Any]:
        return {"$elemMatch": self.value}


class MetaProjectionOperator(ProjectionOperator):
    """Project metadata such as text search scores."""

    @model_serializer
    def serialize(self) -> dict[str, Any]:
        return {"$meta": self.value}


class SliceProjectionOperator(ProjectionOperator):
    """Project a slice of an array field."""

    @model_serializer
    def serialize(self) -> dict[str, Any]:
        return {"$slice": self.value}


ElemMatchProjection = ElemMatchProjectionOperator
MetaProjection = MetaProjectionOperator
SliceProjection = SliceProjectionOperator

__all__ = [
    "ProjectionOperator",
    "ElemMatchProjectionOperator",
    "MetaProjectionOperator",
    "SliceProjectionOperator",
    "ElemMatchProjection",
    "MetaProjection",
    "SliceProjection",
]
