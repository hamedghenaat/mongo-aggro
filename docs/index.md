---
description: Typed MongoDB aggregation and update pipelines for Python with Pydantic, expressions, accumulators, and direct PyMongo support.
---

# Typed MongoDB pipelines for Python

<p align="center">
  <strong>Build aggregation and update pipelines with Pydantic models, Python
  expressions, and direct PyMongo integration.</strong>
</p>

<p align="center">
  <a href="https://github.com/hamedghenaat/mongo-aggro/actions"><img src="https://img.shields.io/github/actions/workflow/status/hamedghenaat/mongo-aggro/ci.yml?branch=main" alt="CI"></a>
  <a href="https://pypi.org/project/mongo-aggro/"><img src="https://img.shields.io/pypi/v/mongo-aggro" alt="PyPI"></a>
  <a href="https://pypi.org/project/mongo-aggro/"><img src="https://img.shields.io/pypi/pyversions/mongo-aggro" alt="Python Versions"></a>
  <a href="https://github.com/hamedghenaat/mongo-aggro/blob/main/LICENSE"><img src="https://img.shields.io/github/license/hamedghenaat/mongo-aggro" alt="License"></a>
</p>

---

**Mongo Aggro** is a typed Python library for building MongoDB aggregation
pipelines, update pipelines, query operators, expressions, and accumulators.
It uses Pydantic v2 models so pipeline definitions remain readable in Python,
serialise nested values automatically, and can be passed directly to PyMongo.

The current release is **0.3.2**. It supports MongoDB 7 and 8 aggregation
stages, extended expressions, find projection operators, and validated update
pipelines.

## At a glance

| If you need to... | Start here |
| --- | --- |
| Install the package and build a first pipeline | [Quick Start](getting-started/quickstart.md) |
| Pass a typed pipeline straight to PyMongo | [Pipeline guide](guide/pipeline.md) |
| Group documents with named accumulators | [Accumulator guide](guide/accumulators.md) |
| Check MongoDB 7 and 8 support | [Compatibility guide](guide/compatibility.md) |
| Browse class signatures | [API Reference](api/index.md) |

Mongo Aggro targets Python 3.12 or newer and depends on Pydantic 2.10 or
newer. `Pipeline` and `UpdatePipeline` serialize nested Mongo Aggro models at
the driver boundary, so application code can keep `F("field")`, expressions,
and accumulator instances in the original stage definitions.

## Features

- 🔒 **Type Safety** - Full Pydantic v2 support with proper type hints
- 🔗 **Seamless Integration** - Works directly with PyMongo's `aggregate()` method
- 📦 **25+ Stages** - All major MongoDB aggregation stages supported
- 📊 **18 Accumulators** - Sum, Avg, Min, Max, Push, and more
- 🔍 **Query Operators** - And, Or, In, Regex, and other operators
- 🎯 **IDE Support** - Full autocompletion and type checking in your IDE
- 🔁 **Update Pipelines** - Validates MongoDB's supported update stages
- 🧩 **MongoDB 7 and 8** - Version-aware stage compatibility metadata

## What Mongo Aggro is for

Mongo Aggro is useful when a Python application needs to construct MongoDB
queries as reusable, typed code instead of assembling unvalidated dictionaries.
Use it to:

- build aggregation pipelines with `$match`, `$group`, `$project`, `$lookup`,
  window stages, search stages, and output stages;
- express field paths and variables with `F`, `V`, and `S` helpers;
- use Python operators such as `F("age") > 18` in aggregation expressions;
- share stage definitions between tests, application code, and documentation;
- validate the restricted stages accepted by MongoDB update pipelines.

## Common questions

### Can a Mongo Aggro pipeline be passed directly to PyMongo?

Yes. `Pipeline` is iterable and serialises nested Mongo Aggro models when it is
iterated. Pass it directly to `collection.aggregate(pipeline)` without calling
`model_dump()` on every stage.

### Does Mongo Aggro require manual `model_dump()` calls?

No. Primitive values, mappings, sequences, expressions, operators, variables,
and Pydantic models can be nested directly inside stages. Serialization happens
at the pipeline boundary.

### Which MongoDB versions does Mongo Aggro support?

Mongo Aggro provides compatibility metadata for MongoDB 7 and MongoDB 8. Use
`supports_stage()` with `MONGODB_7_STAGES` or `MONGODB_8_STAGES` to check a stage
before deploying a pipeline to a specific server version.

### Can Mongo Aggro build update pipelines?

Yes. `UpdatePipeline` validates MongoDB's six supported aggregation stages for
updates: `$addFields`, `$set`, `$project`, `$unset`, `$replaceRoot`, and
`$replaceWith`. `UpdateSteps` represents modifier-style update documents.

## Quick Example

```python
from mongo_aggro import F, Pipeline, Match, Group, Sort, Limit, Sum, Avg

# Build a pipeline
pipeline = Pipeline([
    Match(query={"status": "active"}),
    Group(
        id=F("category"),
        total=Sum(F("amount")),
        count=Sum(1),
    ),
    Sort(fields={"total": -1}),
    Limit(count=10),
])

# Use directly with PyMongo
results = collection.aggregate(pipeline)
```

## Installation

```bash
pip install mongo-aggro
```

Or with Poetry:

```bash
poetry add mongo-aggro
```

## Documentation

- [Getting Started](getting-started/installation.md) - Installation and setup
- [User Guide](guide/pipeline.md) - Learn how to use Mongo Aggro
- [Examples](examples/basic.md) - See practical examples
- [API Reference](api/pipeline.md) - Detailed API documentation

## License

MIT License - see [LICENSE](https://github.com/hamedghenaat/mongo-aggro/blob/main/LICENSE) for details.
