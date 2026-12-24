# Mongo Aggro

Mongo Aggro is a typed Python library for building MongoDB aggregation and
update pipelines with Pydantic v2. It provides readable stage models, Python
expressions, accumulators, query operators, and direct PyMongo integration.

[![PyPI](https://img.shields.io/pypi/v/mongo-aggro)](https://pypi.org/project/mongo-aggro/)
[![Python](https://img.shields.io/pypi/pyversions/mongo-aggro)](https://pypi.org/project/mongo-aggro/)
[![License](https://img.shields.io/pypi/l/mongo-aggro)](https://github.com/hamedghenaat/mongo-aggro/blob/main/LICENSE)

Current release: **0.3.2**

## Features

- **Type-safe** - Pydantic models with full type hints
- **Zero-conversion** - Pass `Pipeline` directly to `collection.aggregate()`
- **Python operators** - Use `F("age") > 18` instead of `{"$gt": ["$age", 18]}`
- **180+ expression operators** - Arithmetic, string, date, array, metadata,
  vector, and time-series expressions
- **MongoDB 7 and 8 stages** - Aggregation stages with release compatibility
  metadata
- **31 query predicates** - Comparison, logical, geospatial, bitwise
- **17 accumulators** - Sum, Avg, Min, Max, Push, TopN, etc.
- **Update pipelines** - Validates MongoDB's six supported update stages

## Installation

```bash
uv add mongo-aggro
# or
pip install mongo-aggro
```

## Quick Start

```python
from mongo_aggro import F, Pipeline, Match, Group, Sort, Expr, Sum

# Traditional approach
pipeline = Pipeline([
    Match(query={"status": "active"}),
    Group(id=F("category"), total=Sum(F("amount"))),
    Sort(fields={"total": -1})
])

# Python operator syntax
pipeline = Pipeline([
    Match(query=Expr(expression=(F("status") == "active"))),
    Group(id=F("category"), total=Sum(F("amount"))),
])

# Pass directly to MongoDB
results = collection.aggregate(pipeline)
```

## Automatic value serialization

You can place primitives, mappings, lists, tuples, sets, field references,
variables, expressions, query operators, and Pydantic models directly inside
stages. Mongo Aggro serializes them when the pipeline is iterated or converted
with `to_list()`.

Custom classes can participate by defining
`model_dump() -> Mapping[str, Any]`. MongoDB driver-native values such as
`datetime` and `ObjectId` are preserved for the driver to encode.

```python
from pydantic import BaseModel
from mongo_aggro import Pipeline, Project


class Tax(BaseModel):
    rate: float


pipeline = Pipeline([
    Project(fields={"tax": Tax(rate=0.2), "count": 3})
])
```

There is no need to call `model_dump()` on each nested value first.

## Variables and update pipelines

Use `V` for a user variable and `S` for MongoDB system variables. `F` remains
the field-path helper.

```python
from mongo_aggro import F, S, V, Set, UpdatePipeline

pipeline = UpdatePipeline([
    Set(fields={"lastSeen": S.NOW, "displayName": V("name")}),
    Set(fields={"normalized": F("displayName")}),
])
collection.update_many({}, pipeline)
```

`UpdatePipeline` accepts only `$addFields`, `$set`, `$project`, `$unset`,
`$replaceRoot`, and `$replaceWith`, matching MongoDB update command rules.

For modifier-style updates, use `UpdateSteps` directly as the update document.

```python
from mongo_aggro import IncUpdate, SetUpdate, UpdateSteps

update = UpdateSteps(
    SetUpdate({"status": "active"}),
    IncUpdate({"attempts": 1}),
)
collection.update_one({"_id": document_id}, update)
```

## Package Structure

```python
# Import from root (most common)
from mongo_aggro import Pipeline, Match, Group, Sort, Expr

# Import expressions from sub-package
from mongo_aggro.expressions import F, AddExpr, ConcatExpr, CondExpr

# Import stages by category
from mongo_aggro.stages import Match, Project, Lookup, SetWindowFields

# Import query operators
from mongo_aggro.operators import In, Regex, GeoWithin, Exists
```

## Expression Operators with Python Syntax

```python
from mongo_aggro import Expr, Match
from mongo_aggro.expressions import F

# Comparison operators
F("age") > 18        # {"$gt": ["$age", 18]}
F("status") == "active"  # {"$eq": ["$status", "active"]}

# Logical operators (use & | ~ instead of and or not)
(F("age") >= 18) & (F("status") == "active")
(F("type") == "premium") | (F("balance") > 1000)

# Use in Match stage
Match(query=Expr(expression=(
    (F("status") == "active") & (F("age") > 18)
)))
```

## Stages

| Category | Stages |
|----------|--------|
| **Core** | Match, Project, Group, Sort, Limit, Skip, Unwind, AddFields, Set, Unset |
| **Join** | Lookup, GraphLookup, UnionWith |
| **Aggregation** | Bucket, BucketAuto, Facet, SortByCount, Count |
| **Output** | Out, Merge |
| **Window** | SetWindowFields, Densify, Fill |
| **Geospatial** | GeoNear |
| **Search** | Search, SearchMeta, VectorSearch, RankFusion |
| **Change Stream** | ChangeStream, ChangeStreamSplitLargeEvent |
| **Admin** | CollStats, IndexStats, CurrentOp, ListSessions |

`QueryStats` and `ShardedDataDistribution` are included for MongoDB 7 and 8.
Use `MONGODB_7_STAGES`, `MONGODB_8_STAGES`, and `supports_stage()` to inspect
server-version availability.

## Expression Operators

| Category | Examples |
|----------|----------|
| **Comparison** | Eq, Ne, Gt, Gte, Lt, Lte, Cmp |
| **Logical** | And, Or, Not |
| **Arithmetic** | Add, Subtract, Multiply, Divide, Mod, Abs, Ceil, Floor |
| **String** | Concat, Split, ToLower, ToUpper, Trim, RegexMatch |
| **Array** | ArraySize, Filter, Map, Reduce, Slice, InArray |
| **Date** | DateAdd, DateDiff, DateToString, Year, Month, Day |
| **Type** | ToDate, ToString, ToInt, Convert, Type |
| **Conditional** | Cond, IfNull, Switch |
| **Set** | SetUnion, SetIntersection, SetDifference |
| **Window** | Rank, DenseRank, Shift, ExpMovingAvg |
| **Metadata and conversion** | Meta, Function, ToUUID, ToHashedIndexKey, Zip |

Projection operators for `find()` are available as `MetaProjection`,
`ElemMatchProjection`, and `SliceProjection`. Update modifiers are grouped in
`mongo_aggro.operators.update`, including `SetUpdate`, `IncUpdate`, `PushUpdate`,
and `UnsetUpdate`.

## Query Predicates

```python
from mongo_aggro import Match, In, Regex, Exists, GeoWithin

Match(query={
    "status": In(values=["active", "pending"]),
    "email": Regex(pattern="@company\\.com$"),
    "profile": Exists(exists=True),
})
```

## Accumulators

```python
from mongo_aggro import F, Group, Sum, Avg, Max, Push

Group(
    id=F("category"),
    total=Sum(F("amount")),
    average=Avg(field="price"),
    highest=Max(field="price"),
    items=Push(field="item"),
)
```

## Documentation

- [Documentation home](https://docs.hamedghenaat.com/mongo-aggro/)
- [User Guide](https://docs.hamedghenaat.com/mongo-aggro/guide/)
- [API Reference](https://docs.hamedghenaat.com/mongo-aggro/api/)
- [Examples](https://docs.hamedghenaat.com/mongo-aggro/examples/)
- [LLM-friendly project summary](https://docs.hamedghenaat.com/mongo-aggro/llms.txt)

Documentation is built in CI and published to GitHub Pages and the public
server at `docs.hamedghenaat.com/mongo-aggro/`.

## License

MIT
