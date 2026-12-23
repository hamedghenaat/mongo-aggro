from typing import Any

from pydantic import BaseModel

from mongo_aggro import AddExpr, F, Match, MongoSerializable, Pipeline, Project


class PriceBreakdown(BaseModel):
    """A user-defined Pydantic value nested in a stage."""

    subtotal: int
    tax: int


class Coordinates:
    """A user-defined value implementing Mongo Aggro's serialization protocol."""

    def __init__(self, longitude: float, latitude: float) -> None:
        self.longitude = longitude
        self.latitude = latitude

    def model_dump(self) -> dict[str, Any]:
        return {
            "type": "Point",
            "coordinates": [self.longitude, self.latitude],
        }


def test_primitive_values_are_preserved() -> None:
    pipeline = Pipeline(
        [
            Project(
                fields={
                    "text": "active",
                    "count": 3,
                    "ratio": 0.5,
                    "enabled": True,
                    "missing": None,
                }
            )
        ]
    )

    assert pipeline.to_list() == [
        {
            "$project": {
                "text": "active",
                "count": 3,
                "ratio": 0.5,
                "enabled": True,
                "missing": None,
            }
        }
    ]


def test_mappings_and_sequences_are_serialized_recursively() -> None:
    pipeline = Pipeline(
        [
            Project(
                fields={
                    "values": (F("first"), 2, {"nested": F("third")}),
                    "tags": {"active", "new"},
                }
            )
        ]
    )

    document = pipeline.to_list()[0]["$project"]
    assert document["values"][:2] == ["$first", 2]
    assert document["values"][2] == {"nested": "$third"}
    assert set(document["tags"]) == {"active", "new"}


def test_pydantic_and_protocol_values_are_supported() -> None:
    assert isinstance(Coordinates(1, 2), MongoSerializable)
    pipeline = Pipeline(
        [
            Match(query={"location": Coordinates(1, 2)}),
            Project(fields={"breakdown": PriceBreakdown(subtotal=10, tax=2)}),
        ]
    )

    assert pipeline.to_list() == [
        {
            "$match": {
                "location": {
                    "type": "Point",
                    "coordinates": [1, 2],
                }
            }
        },
        {"$project": {"breakdown": {"subtotal": 10, "tax": 2}}},
    ]


def test_expression_objects_still_serialize_as_mongodb_expressions() -> None:
    pipeline = Pipeline(
        [
            Project(
                fields={"total": AddExpr(operands=[F("subtotal"), F("tax")])}
            )
        ]
    )

    assert pipeline.to_list() == [
        {"$project": {"total": {"$add": ["$subtotal", "$tax"]}}}
    ]
