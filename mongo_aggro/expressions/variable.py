"""Variable references and variable expression operators."""

from typing import Any

from pydantic import model_serializer

from mongo_aggro.base import serialize_value
from mongo_aggro.expressions.base import ExpressionBase


class Variable:
    """Reference an aggregation variable such as ``$$item``."""

    __slots__ = ("_name",)

    def __init__(self, name: str) -> None:
        normalized = name[2:] if name.startswith("$$") else name
        if normalized.startswith("$") or not normalized:
            raise ValueError("variables must use a name or start with '$$'")
        self._name = normalized

    @property
    def name(self) -> str:
        """Return the variable name without dollar prefixes."""
        return self._name

    def __str__(self) -> str:
        return f"$${self._name}"

    def __repr__(self) -> str:
        return f"Variable({self._name!r})"

    def __hash__(self) -> int:
        return hash(self._name)


class SystemVariable:
    """MongoDB system variables available to aggregation expressions."""

    NOW = Variable("NOW")
    CLUSTER_TIME = Variable("CLUSTER_TIME")
    ROOT = Variable("ROOT")
    CURRENT = Variable("CURRENT")
    REMOVE = Variable("REMOVE")
    DESCEND = Variable("DESCEND")
    PRUNE = Variable("PRUNE")
    KEEP = Variable("KEEP")
    SEARCH_META = Variable("SEARCH_META")
    USER_ROLES = Variable("USER_ROLES")


V = Variable
S = SystemVariable


class LetExpr(ExpressionBase):
    """
    $let expression operator - defines variables for use in expression.

    Example:
        >>> LetExpr(
        ...     vars={"total": MultiplyExpr(operands=[F("price"), F("qty")])},
        ...     in_=GtExpr(left=Field("$$total"), right=100)
        ... ).model_dump()
        {"$let": {"vars": {"total": {...}}, "in": {...}}}
    """

    vars: dict[str, Any]
    in_: Any

    @model_serializer
    def serialize(self) -> dict[str, Any]:
        """Serialize to MongoDB $let expression."""
        return {
            "$let": {
                "vars": {k: serialize_value(v) for k, v in self.vars.items()},
                "in": serialize_value(self.in_),
            }
        }


class LiteralExpr(ExpressionBase):
    """
    $literal expression operator - returns value without parsing.

    Example:
        >>> LiteralExpr(value="$field").model_dump()
        {"$literal": "$field"}
    """

    value: Any

    @model_serializer
    def serialize(self) -> dict[str, Any]:
        """Serialize to MongoDB $literal expression."""
        return {"$literal": self.value}


class RandExpr(ExpressionBase):
    """
    $rand expression operator - returns random float between 0 and 1.

    Example:
        >>> RandExpr().model_dump()
        {"$rand": {}}
    """

    @model_serializer
    def serialize(self) -> dict[str, Any]:
        """Serialize to MongoDB $rand expression."""
        return {"$rand": {}}


__all__ = [
    "Variable",
    "SystemVariable",
    "V",
    "S",
    "LetExpr",
    "LiteralExpr",
    "RandExpr",
]
