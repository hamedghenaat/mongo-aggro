"""Accumulator operators for MongoDB $group stage."""

from typing import Any

from pydantic import BaseModel, ConfigDict, Field

from mongo_aggro.expressions.base import Field as FieldPath


class Accumulator(BaseModel):
    """Base class for accumulator operators used in $group stage."""

    model_config = ConfigDict(
        populate_by_name=True,
        extra="forbid",
        arbitrary_types_allowed=True,
    )

    name: str | None = Field(
        default=None,
        description="Output field name",
    )

    @property
    def output_name(self) -> str:
        """Return the output name or raise when it was not assigned."""
        if self.name is None:
            raise ValueError(
                "an accumulator needs a name before it can be serialized"
            )
        return self.name

    def model_dump(self, **kwargs: Any) -> dict[str, dict[str, Any]]:
        raise NotImplementedError


class Sum(Accumulator):
    """
    $sum accumulator - sums numeric values.

    Example:
        >>> Sum(name="totalQuantity", field="quantity").model_dump()
        {"totalQuantity": {"$sum": "$quantity"}}

        >>> Sum(name="count", value=1).model_dump()
        {"count": {"$sum": 1}}
    """

    field: str | FieldPath | None = Field(
        default=None, description="Field path to sum (without $)"
    )
    value: int | float | None = Field(
        default=None, description="Literal value to sum (e.g., 1 for counting)"
    )

    def __init__(
        self,
        operand: FieldPath | int | float | None = None,
        *,
        name: str | None = None,
        field: str | FieldPath | None = None,
        value: int | float | None = None,
    ) -> None:
        """Create a sum from a field reference or literal value."""
        if operand is not None:
            if field is not None or value is not None:
                raise TypeError("pass an operand or field/value, not both")
            if isinstance(operand, FieldPath):
                field = operand
            elif isinstance(operand, int | float):
                value = operand
            else:
                raise TypeError("Sum operand must be a Field, int, or float")
        super().__init__(name=name, field=field, value=value)

    def model_dump(self, **kwargs: Any) -> dict[str, dict[str, Any]]:
        if self.field is not None:
            if isinstance(self.field, FieldPath):
                field_path = str(self.field)
            else:
                field_path = (
                    f"${self.field}"
                    if not self.field.startswith("$")
                    else self.field
                )
            return {self.output_name: {"$sum": field_path}}
        return {self.output_name: {"$sum": self.value}}


class Avg(Accumulator):
    """
    $avg accumulator - calculates average of numeric values.

    Example:
        >>> Avg(name="avgPrice", field="price").model_dump()
        {"avgPrice": {"$avg": "$price"}}
    """

    field: str = Field(..., description="Field path to average (without $)")

    def model_dump(self, **kwargs: Any) -> dict[str, dict[str, Any]]:
        field_path = (
            f"${self.field}" if not self.field.startswith("$") else self.field
        )
        return {self.output_name: {"$avg": field_path}}


class Min(Accumulator):
    """
    $min accumulator - returns minimum value.

    Example:
        >>> Min(name="minPrice", field="price").model_dump()
        {"minPrice": {"$min": "$price"}}
    """

    field: str = Field(..., description="Field path (without $)")

    def model_dump(self, **kwargs: Any) -> dict[str, dict[str, Any]]:
        field_path = (
            f"${self.field}" if not self.field.startswith("$") else self.field
        )
        return {self.output_name: {"$min": field_path}}


class Max(Accumulator):
    """
    $max accumulator - returns maximum value.

    Example:
        >>> Max(name="maxPrice", field="price").model_dump()
        {"maxPrice": {"$max": "$price"}}
    """

    field: str = Field(..., description="Field path (without $)")

    def model_dump(self, **kwargs: Any) -> dict[str, dict[str, Any]]:
        field_path = (
            f"${self.field}" if not self.field.startswith("$") else self.field
        )
        return {self.output_name: {"$max": field_path}}


class First(Accumulator):
    """
    $first accumulator - returns first value in group.

    Example:
        >>> First(name="firstItem", field="item").model_dump()
        {"firstItem": {"$first": "$item"}}
    """

    field: str = Field(..., description="Field path (without $)")

    def model_dump(self, **kwargs: Any) -> dict[str, dict[str, Any]]:
        field_path = (
            f"${self.field}" if not self.field.startswith("$") else self.field
        )
        return {self.output_name: {"$first": field_path}}


class Last(Accumulator):
    """
    $last accumulator - returns last value in group.

    Example:
        >>> Last(name="lastItem", field="item").model_dump()
        {"lastItem": {"$last": "$item"}}
    """

    field: str = Field(..., description="Field path (without $)")

    def model_dump(self, **kwargs: Any) -> dict[str, dict[str, Any]]:
        field_path = (
            f"${self.field}" if not self.field.startswith("$") else self.field
        )
        return {self.output_name: {"$last": field_path}}


class Push(Accumulator):
    """
    $push accumulator - creates array of values.

    Example:
        >>> Push(name="items", field="item").model_dump()
        {"items": {"$push": "$item"}}

        >>> Push(
            name="details",
            expression={"name": "$name", "qty": "$qty"}
        ).model_dump()
        {"details": {"$push": {"name": "$name", "qty": "$qty"}}}
    """

    field: str | None = Field(
        default=None, description="Field path to push (without $)"
    )
    expression: dict[str, Any] | None = Field(
        default=None, description="Expression to push"
    )

    def model_dump(self, **kwargs: Any) -> dict[str, dict[str, Any]]:
        if self.expression is not None:
            return {self.output_name: {"$push": self.expression}}
        field_path = (
            f"${self.field}"
            if self.field and not self.field.startswith("$")
            else self.field
        )
        return {self.output_name: {"$push": field_path}}


class AddToSet(Accumulator):
    """
    $addToSet accumulator - creates array of unique values.

    Example:
        >>> AddToSet(name="uniqueTags", field="tag").model_dump()
        {"uniqueTags": {"$addToSet": "$tag"}}
    """

    field: str = Field(..., description="Field path (without $)")

    def model_dump(self, **kwargs: Any) -> dict[str, dict[str, Any]]:
        field_path = (
            f"${self.field}" if not self.field.startswith("$") else self.field
        )
        return {self.output_name: {"$addToSet": field_path}}


class StdDevPop(Accumulator):
    """
    $stdDevPop accumulator - population standard deviation.

    Example:
        >>> StdDevPop(name="stdDev", field="score").model_dump()
        {"stdDev": {"$stdDevPop": "$score"}}
    """

    field: str = Field(..., description="Field path (without $)")

    def model_dump(self, **kwargs: Any) -> dict[str, dict[str, Any]]:
        field_path = (
            f"${self.field}" if not self.field.startswith("$") else self.field
        )
        return {self.output_name: {"$stdDevPop": field_path}}


class StdDevSamp(Accumulator):
    """
    $stdDevSamp accumulator - sample standard deviation.

    Example:
        >>> StdDevSamp(name="stdDevSample", field="score").model_dump()
        {"stdDevSample": {"$stdDevSamp": "$score"}}
    """

    field: str = Field(..., description="Field path (without $)")

    def model_dump(self, **kwargs: Any) -> dict[str, dict[str, Any]]:
        field_path = (
            f"${self.field}" if not self.field.startswith("$") else self.field
        )
        return {self.output_name: {"$stdDevSamp": field_path}}


class Count_(Accumulator):
    """
    $count accumulator - counts documents in group (MongoDB 5.0+).

    Example:
        >>> Count_(name="totalDocs").model_dump()
        {"totalDocs": {"$count": {}}}
    """

    def model_dump(self, **kwargs: Any) -> dict[str, dict[str, Any]]:
        return {self.output_name: {"$count": {}}}


class MergeObjects(Accumulator):
    """
    $mergeObjects accumulator - merges documents into single document.

    Example:
        >>> MergeObjects(name="merged", field="details").model_dump()
        {"merged": {"$mergeObjects": "$details"}}
    """

    field: str = Field(..., description="Field path (without $)")

    def model_dump(self, **kwargs: Any) -> dict[str, dict[str, Any]]:
        field_path = (
            f"${self.field}" if not self.field.startswith("$") else self.field
        )
        return {self.output_name: {"$mergeObjects": field_path}}


class Accumulate(Accumulator):
    """
    $accumulator - custom JavaScript accumulator (MongoDB 4.4+).

    Example:
        >>> Accumulate(  # noqa
        ...     name="custom",
        ...     init="function() { return { count: 0 } }",
        ...     accumulate="function(state, val) { state.count++; return state }",
        ...     merge="function(s1, s2) { return { count: s1.count + s2.count } }",
        ...     finalize="function(state) { return state.count }",
        ...     lang="js"
        ... ).model_dump()
    """

    init: str = Field(..., description="Init function")
    accumulate: str = Field(..., description="Accumulate function")
    merge: str = Field(..., description="Merge function")
    finalize: str | None = Field(default=None, description="Finalize function")
    init_args: list[Any] | None = Field(
        default=None,
        validation_alias="initArgs",
        serialization_alias="initArgs",
        description="Init function arguments",
    )
    accumulate_args: list[Any] | None = Field(
        default=None,
        validation_alias="accumulateArgs",
        serialization_alias="accumulateArgs",
        description="Accumulate function arguments",
    )
    lang: str = Field(default="js", description="Language (js)")

    def model_dump(self, **kwargs: Any) -> dict[str, dict[str, Any]]:
        result: dict[str, Any] = {
            "init": self.init,
            "accumulate": self.accumulate,
            "merge": self.merge,
            "lang": self.lang,
        }
        if self.finalize is not None:
            result["finalize"] = self.finalize
        if self.init_args is not None:
            result["initArgs"] = self.init_args
        if self.accumulate_args is not None:
            result["accumulateArgs"] = self.accumulate_args
        return {self.output_name: {"$accumulator": result}}


class TopN(Accumulator):
    """
    $topN accumulator - returns top N elements (MongoDB 5.2+).

    Example:
        >>> TopN(
        ...     name="top3",
        ...     n=3,
        ...     sort_by={"score": -1},
        ...     output="$item"
        ... ).model_dump()
        {
            "top3": {
                "$topN": {"n": 3, "sortBy": {"score": -1},
                "output": "$item"}
            }
        }
    """

    n: int = Field(..., gt=0, description="Number of results")
    sort_by: dict[str, int] = Field(
        ...,
        validation_alias="sortBy",
        serialization_alias="sortBy",
        description="Sort specification",
    )
    output: str | dict[str, Any] = Field(..., description="Output expression")

    def model_dump(self, **kwargs: Any) -> dict[str, dict[str, Any]]:
        return {
            self.output_name: {
                "$topN": {
                    "n": self.n,
                    "sortBy": self.sort_by,
                    "output": self.output,
                }
            }
        }


class BottomN(Accumulator):
    """
    $bottomN accumulator - returns bottom N elements (MongoDB 5.2+).

    Example:
        >>> BottomN(
        ...     name="bottom3",
        ...     n=3,
        ...     sort_by={"score": -1},
        ...     output="$item"
        ... ).model_dump()
        {
            "bottom3": {
                "$bottomN": {"n": 3, "sortBy": {"score": -1},
                "output": "$item"}
            }
        }
    """

    n: int = Field(..., gt=0, description="Number of results")
    sort_by: dict[str, int] = Field(
        ...,
        validation_alias="sortBy",
        serialization_alias="sortBy",
        description="Sort specification",
    )
    output: str | dict[str, Any] = Field(..., description="Output expression")

    def model_dump(self, **kwargs: Any) -> dict[str, dict[str, Any]]:
        return {
            self.output_name: {
                "$bottomN": {
                    "n": self.n,
                    "sortBy": self.sort_by,
                    "output": self.output,
                }
            }
        }


class FirstN(Accumulator):
    """
    $firstN accumulator - returns first N elements (MongoDB 5.2+).

    Example:
        >>> FirstN(name="first3", n=3, input="$item").model_dump()
        {"first3": {"$firstN": {"n": 3, "input": "$item"}}}
    """

    n: int = Field(..., gt=0, description="Number of results")
    input: str | dict[str, Any] = Field(..., description="Input expression")

    def model_dump(self, **kwargs: Any) -> dict[str, dict[str, Any]]:
        return {
            self.output_name: {"$firstN": {"n": self.n, "input": self.input}}
        }


class LastN(Accumulator):
    """
    $lastN accumulator - returns last N elements (MongoDB 5.2+).

    Example:
        >>> LastN(name="last3", n=3, input="$item").model_dump()
        {"last3": {"$lastN": {"n": 3, "input": "$item"}}}
    """

    n: int = Field(..., gt=0, description="Number of results")
    input: str | dict[str, Any] = Field(..., description="Input expression")

    def model_dump(self, **kwargs: Any) -> dict[str, dict[str, Any]]:
        return {
            self.output_name: {"$lastN": {"n": self.n, "input": self.input}}
        }


class MaxN(Accumulator):
    """
    $maxN accumulator - returns N maximum values (MongoDB 5.2+).

    Example:
        >>> MaxN(name="top3Scores", n=3, input="$score").model_dump()
        {"top3Scores": {"$maxN": {"n": 3, "input": "$score"}}}
    """

    n: int = Field(..., gt=0, description="Number of results")
    input: str | dict[str, Any] = Field(..., description="Input expression")

    def model_dump(self, **kwargs: Any) -> dict[str, dict[str, Any]]:
        return {
            self.output_name: {"$maxN": {"n": self.n, "input": self.input}}
        }


class MinN(Accumulator):
    """
    $minN accumulator - returns N minimum values (MongoDB 5.2+).

    Example:
        >>> MinN(name="lowest3", n=3, input="$score").model_dump()
        {"lowest3": {"$minN": {"n": 3, "input": "$score"}}}
    """

    n: int = Field(..., gt=0, description="Number of results")
    input: str | dict[str, Any] = Field(..., description="Input expression")

    def model_dump(self, **kwargs: Any) -> dict[str, dict[str, Any]]:
        return {
            self.output_name: {"$minN": {"n": self.n, "input": self.input}}
        }


def merge_accumulators(*accumulators: Accumulator) -> dict[str, Any]:
    """
    Combine typed accumulator instances into a dict for Group stage.

    This helper provides type-safe accumulator definitions with IDE
    autocomplete and validation, instead of writing raw MongoDB dicts.

    Args:
        *accumulators: Accumulator instances (Sum, Avg, Max, etc.)

    Returns:
        Combined dict suitable for Group's accumulators parameter.

    Example:
        Using typed accumulators (recommended for type safety):

        >>> Group(
        ...     id="$category",
        ...     accumulators=merge_accumulators(
        ...         Sum(name="total", field="amount"),
        ...         Avg(name="average", field="price"),
        ...         Count_(name="count"),
        ...     )
        ... )

        Equivalent raw dict (less type safety):

        >>> Group(
        ...     id="$category",
        ...     accumulators={
        ...         "total": {"$sum": "$amount"},
        ...         "average": {"$avg": "$price"},
        ...         "count": {"$count": {}},
        ...     }
        ... )
    """
    result: dict[str, Any] = {}
    for acc in accumulators:
        result.update(acc.model_dump())
    return result
