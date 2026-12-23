"""Expression and accumulator operators added in MongoDB 7 and 8."""

from typing import Any, ClassVar

from pydantic import model_serializer

from mongo_aggro.expressions.base import ExpressionBase


class ExtendedExpression(ExpressionBase):
    """Base for operators whose operands may be positional or named."""

    value: Any = None
    _operator: ClassVar[str]

    def __init__(self, *operands: Any, **named_operands: Any) -> None:
        if operands and named_operands:
            raise TypeError("use positional or named operands, not both")
        if len(operands) == 1:
            value = operands[0]
        elif operands:
            value = list(operands)
        elif named_operands and set(named_operands) == {"value"}:
            value = named_operands["value"]
        elif named_operands:
            value = named_operands
        else:
            value = None
        super().__init__(value=value)

    @model_serializer
    def serialize(self) -> dict[str, Any]:
        return {self._operator: self.value}


class AccumulatorExpr(ExtendedExpression):
    """``$accumulator`` custom accumulator expression."""

    _operator = "$accumulator"


class AddToSetExpr(ExtendedExpression):
    _operator = "$addToSet"


class AvgExpr(ExtendedExpression):
    _operator = "$avg"


class CountExpr(ExtendedExpression):
    _operator = "$count"


class CreateObjectIdExpr(ExtendedExpression):
    _operator = "$createObjectId"


class FirstExpr(ExtendedExpression):
    _operator = "$first"


class FunctionExpr(ExtendedExpression):
    _operator = "$function"


class HashExpr(ExtendedExpression):
    _operator = "$hash"


class HexHashExpr(ExtendedExpression):
    _operator = "$hexString"


class IndexOfBytesExpr(ExtendedExpression):
    _operator = "$indexOfBytes"


class IndexOfCPExpr(ExtendedExpression):
    _operator = "$indexOfCP"


class InExpr(ExtendedExpression):
    _operator = "$in"


class LastExpr(ExtendedExpression):
    _operator = "$last"


class MaxExpr(ExtendedExpression):
    _operator = "$max"


class MedianExpr(ExtendedExpression):
    _operator = "$median"


class MetaExpr(ExtendedExpression):
    _operator = "$meta"


class MinExpr(ExtendedExpression):
    _operator = "$min"


class PercentileExpr(ExtendedExpression):
    _operator = "$percentile"


class PushExpr(ExtendedExpression):
    _operator = "$push"


class SampleRateExpr(ExtendedExpression):
    _operator = "$sampleRate"


class SimilarityCosineExpr(ExtendedExpression):
    _operator = "$similarityCosine"


class SimilarityDotProductExpr(ExtendedExpression):
    _operator = "$similarityDotProduct"


class SimilarityEuclideanExpr(ExtendedExpression):
    _operator = "$similarityEuclidean"


class SizeExpr(ExtendedExpression):
    _operator = "$size"


class StdDevPopExpr(ExtendedExpression):
    _operator = "$stdDevPop"


class StdDevSampExpr(ExtendedExpression):
    _operator = "$stdDevSamp"


class StrLenBytesExpr(ExtendedExpression):
    _operator = "$strLenBytes"


class SubstrBytesExpr(ExtendedExpression):
    _operator = "$substrBytes"


class SubstrExpr(ExtendedExpression):
    _operator = "$substr"


class ToArrayExpr(ExtendedExpression):
    _operator = "$toArray"


class ToHashedIndexKeyExpr(ExtendedExpression):
    _operator = "$toHashedIndexKey"


class ToObjectExpr(ExtendedExpression):
    _operator = "$toObject"


class ToUUIDExpr(ExtendedExpression):
    _operator = "$toUUID"


ToUuidExpr = ToUUIDExpr


class TsIncrementExpr(ExtendedExpression):
    _operator = "$tsIncrement"


class TsSecondExpr(ExtendedExpression):
    _operator = "$tsSecond"


class SumExpr(ExtendedExpression):
    _operator = "$sum"


class ZipExpr(ExtendedExpression):
    _operator = "$zip"


__all__ = [
    "ExtendedExpression",
    "AccumulatorExpr",
    "AddToSetExpr",
    "AvgExpr",
    "CountExpr",
    "CreateObjectIdExpr",
    "FirstExpr",
    "FunctionExpr",
    "HashExpr",
    "HexHashExpr",
    "IndexOfBytesExpr",
    "IndexOfCPExpr",
    "InExpr",
    "LastExpr",
    "MaxExpr",
    "MedianExpr",
    "MetaExpr",
    "MinExpr",
    "PercentileExpr",
    "PushExpr",
    "SampleRateExpr",
    "SimilarityCosineExpr",
    "SimilarityDotProductExpr",
    "SimilarityEuclideanExpr",
    "SizeExpr",
    "StdDevPopExpr",
    "StdDevSampExpr",
    "StrLenBytesExpr",
    "SubstrBytesExpr",
    "SubstrExpr",
    "ToArrayExpr",
    "ToHashedIndexKeyExpr",
    "ToObjectExpr",
    "ToUUIDExpr",
    "ToUuidExpr",
    "TsIncrementExpr",
    "TsSecondExpr",
    "SumExpr",
    "ZipExpr",
]
