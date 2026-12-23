"""MongoDB update modifier operators.

Each class represents one update modifier and serializes to the modifier's
MongoDB spelling. The classes are also usable in nested update documents.
"""

from typing import Any, ClassVar

from pydantic import BaseModel, ConfigDict, model_serializer


class UpdateOperator(BaseModel):
    """Base model for an update modifier."""

    model_config = ConfigDict(arbitrary_types_allowed=True, extra="forbid")
    value: Any = None
    _operator: ClassVar[str]

    def __init__(self, value: Any = None, **kwargs: Any) -> None:
        if kwargs:
            if value is not None:
                raise TypeError("use a positional value or named fields")
            value = kwargs
        super().__init__(value=value)

    @model_serializer
    def serialize(self) -> dict[str, Any]:
        return {self._operator: self.value}


class SetUpdateOperator(UpdateOperator):
    """``$set`` update modifier."""

    _operator = "$set"


class PushUpdateOperator(UpdateOperator):
    """``$push`` update modifier."""

    _operator = "$push"


class AddToSetUpdateOperator(UpdateOperator):
    """``$addToSet`` update modifier."""

    _operator = "$addToSet"


class EachUpdateOperator(UpdateOperator):
    """``$each`` array update modifier."""

    _operator = "$each"


class PositionUpdateOperator(UpdateOperator):
    """``$position`` array update modifier."""

    _operator = "$position"


class SliceUpdateOperator(UpdateOperator):
    """``$slice`` array update modifier."""

    _operator = "$slice"


class SortUpdateOperator(UpdateOperator):
    """``$sort`` array update modifier."""

    _operator = "$sort"


class PopUpdateOperator(UpdateOperator):
    """``$pop`` array update modifier."""

    _operator = "$pop"


class PullUpdateOperator(UpdateOperator):
    """``$pull`` update modifier."""

    _operator = "$pull"


class PullAllUpdateOperator(UpdateOperator):
    """``$pullAll`` update modifier."""

    _operator = "$pullAll"


class BitUpdateOperator(UpdateOperator):
    """``$bit`` update modifier."""

    _operator = "$bit"


class CurrentDateUpdateOperator(UpdateOperator):
    """``$currentDate`` update modifier."""

    _operator = "$currentDate"


class IncUpdateOperator(UpdateOperator):
    """``$inc`` update modifier."""

    _operator = "$inc"


class MinUpdateOperator(UpdateOperator):
    """``$min`` update modifier."""

    _operator = "$min"


class MaxUpdateOperator(UpdateOperator):
    """``$max`` update modifier."""

    _operator = "$max"


class MulUpdateOperator(UpdateOperator):
    """``$mul`` update modifier."""

    _operator = "$mul"


class RenameUpdateOperator(UpdateOperator):
    """``$rename`` update modifier."""

    _operator = "$rename"


class SetOnInsertUpdateOperator(UpdateOperator):
    """``$setOnInsert`` update modifier."""

    _operator = "$setOnInsert"


class UnsetUpdateOperator(UpdateOperator):
    """``$unset`` update modifier."""

    _operator = "$unset"


SetUpdate = SetUpdateOperator
PushUpdate = PushUpdateOperator
AddToSetUpdate = AddToSetUpdateOperator
EachUpdate = EachUpdateOperator
PositionUpdate = PositionUpdateOperator
SliceUpdate = SliceUpdateOperator
SortUpdate = SortUpdateOperator
PopUpdate = PopUpdateOperator
PullUpdate = PullUpdateOperator
PullAllUpdate = PullAllUpdateOperator
BitUpdate = BitUpdateOperator
CurrentDateUpdate = CurrentDateUpdateOperator
IncUpdate = IncUpdateOperator
MinUpdate = MinUpdateOperator
MaxUpdate = MaxUpdateOperator
MulUpdate = MulUpdateOperator
RenameUpdate = RenameUpdateOperator
SetOnInsertUpdate = SetOnInsertUpdateOperator
UnsetUpdate = UnsetUpdateOperator

__all__ = [
    "UpdateOperator",
    "SetUpdateOperator",
    "PushUpdateOperator",
    "AddToSetUpdateOperator",
    "EachUpdateOperator",
    "PositionUpdateOperator",
    "SliceUpdateOperator",
    "SortUpdateOperator",
    "PopUpdateOperator",
    "PullUpdateOperator",
    "PullAllUpdateOperator",
    "BitUpdateOperator",
    "CurrentDateUpdateOperator",
    "IncUpdateOperator",
    "MinUpdateOperator",
    "MaxUpdateOperator",
    "MulUpdateOperator",
    "RenameUpdateOperator",
    "SetOnInsertUpdateOperator",
    "UnsetUpdateOperator",
    "SetUpdate",
    "PushUpdate",
    "AddToSetUpdate",
    "EachUpdate",
    "PositionUpdate",
    "SliceUpdate",
    "SortUpdate",
    "PopUpdate",
    "PullUpdate",
    "PullAllUpdate",
    "BitUpdate",
    "CurrentDateUpdate",
    "IncUpdate",
    "MinUpdate",
    "MaxUpdate",
    "MulUpdate",
    "RenameUpdate",
    "SetOnInsertUpdate",
    "UnsetUpdate",
]
