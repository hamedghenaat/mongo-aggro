from mongo_aggro import (
    AddExpr,
    Expr,
    F,
    Group,
    IncUpdate,
    Match,
    Pipeline,
    Project,
    SetUpdate,
    Sum,
    UpdateSteps,
)
from mongo_aggro.stages import Facet, Lookup, Set, SetWindowFields


def test_pipeline_serializes_nested_query_and_expression_objects() -> None:
    expression = (F("status") == "active") & (F("age") > 18)
    pipeline = Pipeline(
        [
            Match(query=Expr(expression=expression)),
            Project(
                fields={
                    "total": AddExpr(operands=[F("subtotal"), F("tax")]),
                }
            ),
        ]
    )

    assert pipeline.to_list() == [
        {
            "$match": {
                "$expr": {
                    "$and": [
                        {"$eq": ["$status", "active"]},
                        {"$gt": ["$age", 18]},
                    ]
                }
            }
        },
        {"$project": {"total": {"$add": ["$subtotal", "$tax"]}}},
    ]


def test_pipeline_serializes_accumulators_without_manual_dumping() -> None:
    pipeline = Pipeline(
        [
            Group(
                id=F("category"),
                accumulators={"total": {"$sum": F("amount")}},
            )
        ]
    )

    assert pipeline.to_list() == [
        {"$group": {"_id": "$category", "total": {"$sum": "$amount"}}}
    ]


def test_update_steps_are_mapping_compatible() -> None:
    update = UpdateSteps(
        SetUpdate({"status": "active"}),
        IncUpdate({"attempts": 1}),
    )

    assert dict(update) == {
        "$set": {"status": "active"},
        "$inc": {"attempts": 1},
    }
    assert update.model_dump() == dict(update)


def test_accumulator_helper_remains_usable_inside_group() -> None:
    from mongo_aggro import merge_accumulators

    pipeline = Pipeline(
        [
            Group(
                id="$category",
                accumulators=merge_accumulators(
                    Sum(name="total", field="amount")
                ),
            )
        ]
    )

    assert pipeline.to_list() == [
        {"$group": {"_id": "$category", "total": {"$sum": "$amount"}}}
    ]


def test_group_accepts_accumulator_objects_without_manual_dumping() -> None:
    pipeline = Pipeline(
        [
            Group(
                id="$category",
                accumulators={"total": Sum(name="total", field="amount")},
            )
        ]
    )

    assert pipeline.to_list() == [
        {"$group": {"_id": "$category", "total": {"$sum": "$amount"}}}
    ]


def test_pipeline_boundary_serializes_nested_values_in_other_stage_families() -> (
    None
):
    pipeline = Pipeline(
        [
            Set(fields={"total": AddExpr(operands=[F("price"), 1])}),
            Lookup(
                from_collection="orders",
                let={"customer": F("customer_id")},
                pipeline=Pipeline(
                    [Match(query=Expr(expression=F("status") == "open"))]
                ),
                as_field="orders",
            ),
            Facet(
                pipelines={
                    "totals": Pipeline(
                        [
                            Project(
                                fields={
                                    "total": AddExpr(
                                        operands=[F("subtotal"), F("tax")]
                                    )
                                }
                            )
                        ]
                    )
                }
            ),
            SetWindowFields(
                partition_by=F("department"),
                sort_by={"created_at": 1},
                output={"running": AddExpr(operands=[F("amount"), 1])},
            ),
        ]
    )

    assert pipeline.to_list() == [
        {"$set": {"total": {"$add": ["$price", 1]}}},
        {
            "$lookup": {
                "from": "orders",
                "let": {"customer": "$customer_id"},
                "pipeline": [
                    {"$match": {"$expr": {"$eq": ["$status", "open"]}}}
                ],
                "as": "orders",
            }
        },
        {
            "$facet": {
                "totals": [
                    {"$project": {"total": {"$add": ["$subtotal", "$tax"]}}}
                ]
            }
        },
        {
            "$setWindowFields": {
                "partitionBy": "$department",
                "sortBy": {"created_at": 1},
                "output": {"running": {"$add": ["$amount", 1]}},
            }
        },
    ]
