---
description: Use Pipeline and UpdatePipeline to serialize nested values and pass typed MongoDB pipelines directly to PyMongo.
---

# Pipeline

The `Pipeline` class is the core component of Mongo Aggro. It acts as a container for aggregation stages and can be passed directly to MongoDB's `aggregate()` method.

## Creating a Pipeline

Pipeline boundaries serialize nested Mongo Aggro objects automatically. Pass
expressions and query operators directly into stages.

```python
from mongo_aggro import Expr, F, Match, Pipeline, Project
from mongo_aggro.expressions import AddExpr

expr = (F("status") == "active") & (F("age") > 18)
pipeline = Pipeline([
    Match(query=Expr(expression=expr)),
    Project(fields={"total": AddExpr(operands=[F("subtotal"), F("tax")])}),
])
```

The pipeline can be passed directly to `collection.aggregate(pipeline)`.

## Values inside stages

Stage fields accept normal Python values and Mongo Aggro objects. The pipeline
serializes nested values when it is iterated or converted with `to_list()`.

- Primitive values such as `str`, `int`, `float`, `bool`, and `None` pass
  through unchanged.
- Dictionaries and other mappings are serialized recursively by key and value.
- Lists, tuples, and sets become MongoDB arrays. Values nested inside them are
  serialized as well.
- `F(...)`, `V(...)`, `S.*`, expressions, query operators, and other Mongo
  Aggro models become their MongoDB document forms.
- Your own Pydantic models are serialized through `model_dump()`.
- A custom class can provide `model_dump() -> Mapping[str, Any]` to participate
  in the same process.
- Driver-native values such as `datetime` and `ObjectId` remain unchanged so
  PyMongo or another MongoDB driver can encode them.

Unknown objects also remain unchanged. The driver must know how to encode such
an object before the command is sent to MongoDB.

```python
from datetime import datetime
from typing import Any

from pydantic import BaseModel

from mongo_aggro import F, Pipeline, Project


class Tax(BaseModel):
    rate: float


class Point:
    def __init__(self, longitude: float, latitude: float) -> None:
        self.longitude = longitude
        self.latitude = latitude

    def model_dump(self) -> dict[str, Any]:
        return {
            "type": "Point",
            "coordinates": [self.longitude, self.latitude],
        }


pipeline = Pipeline([
    Project(fields={
        "name": "Ada",
        "attempts": 3,
        "enabled": True,
        "tax": Tax(rate=0.2),
        "location": Point(51.4, 35.7),
        "created_at": datetime(2024, 1, 1),
        "source": {"field": F("origin")},
    })
])
```

The custom `Point` value and the nested `F("origin")` are converted when the
pipeline is passed to the driver. There is no need to call `model_dump()` on
each value first.

### From a List of Stages

```python
from mongo_aggro import Pipeline, Match, Sort, Limit

pipeline = Pipeline([
    Match(query={"status": "active"}),
    Sort(fields={"created_at": -1}),
    Limit(count=10),
])
```

### Empty Pipeline with Method Chaining

```python
pipeline = (
    Pipeline()
    .add_stage(Match(query={"status": "active"}))
    .add_stage(Sort(fields={"created_at": -1}))
    .add_stage(Limit(count=10))
)
```

## Pipeline Methods

### `add_stage(stage)`

Adds a stage to the end of the pipeline. Returns `self` for chaining.

```python
pipeline = Pipeline()
pipeline.add_stage(Match(query={"x": 1}))
pipeline.add_stage(Limit(count=5))
```

### `to_list()`

Returns the pipeline as a list of dictionaries.

```python
stages = pipeline.to_list()
# [{"$match": {"x": 1}}, {"$limit": 5}]
```

### Checking the number of stages

Use normal Python length checking with `len(pipeline)`.

```python
print(len(pipeline))  # 2
```

### Iterating over stages

Use a normal `for` loop to inspect the serialized stages. This same iteration
behavior is what allows direct use with PyMongo.

```python
for stage in pipeline:
    print(stage)
```

## Direct MongoDB Integration

`Pipeline` is iterable, so MongoDB's `aggregate()` method can consume it
directly:

```python
from pymongo import MongoClient
from mongo_aggro import Pipeline, Match, Limit

client = MongoClient()
collection = client.mydb.mycollection

pipeline = Pipeline([
    Match(query={"active": True}),
    Limit(count=100),
])

# No need to call .to_list() - pipeline is directly iterable
results = collection.aggregate(pipeline)
```

## Pipeline Reusability

Pipelines can be iterated multiple times:

```python
pipeline = Pipeline([Match(query={"x": 1})])

# First iteration
first_run = list(collection.aggregate(pipeline))

# Second iteration - works fine
second_run = list(collection.aggregate(pipeline))
```

## Combining Pipelines

You can combine stages from multiple sources:

```python
base_stages = [
    Match(query={"active": True}),
    Sort(fields={"date": -1}),
]

pagination_stages = [
    Skip(count=20),
    Limit(count=10),
]

pipeline = Pipeline(base_stages + pagination_stages)
```

## Update pipelines

MongoDB update commands accept a restricted aggregation pipeline. Use
`UpdatePipeline` to validate that restriction before sending the command.

```python
from mongo_aggro import Set, Unset, UpdatePipeline

pipeline = UpdatePipeline([
    Set(fields={"modified": True}),
    Unset(fields=["legacyField"]),
])

collection.update_many({"active": True}, pipeline)
```

The accepted stages are `$addFields`, `$set`, `$project`, `$unset`,
`$replaceRoot`, and `$replaceWith`. Adding `$match`, `$group`, or another
aggregation-only stage raises `ValueError`.
