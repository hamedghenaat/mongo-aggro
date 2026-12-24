---
description: Check Mongo Aggro stage compatibility metadata for MongoDB 7 and 8 aggregation and update pipelines.
---

# MongoDB compatibility

Mongo Aggro tracks the aggregation stage set documented for MongoDB 7 and 8.
The Python API keeps stage classes stable while exposing the release metadata
needed when an application supports multiple server versions.

```python
from mongo_aggro import (
    MONGODB_7_STAGES,
    MONGODB_8_STAGES,
    supports_stage,
)

supports_stage("$queryStats", 7)       # True
supports_stage("$rankFusion", 7)       # False
supports_stage("$rankFusion", 8)       # True
```

`MONGODB_7_STAGES` and `MONGODB_8_STAGES` are immutable sets of MongoDB stage
names. `supports_stage()` raises `ValueError` for a version outside 7 or 8.

## Stages shared with update commands

MongoDB update pipelines accept only these aggregation stages.

- `$addFields` and `$set`
- `$project` and `$unset`
- `$replaceRoot` and `$replaceWith`

`UpdatePipeline` enforces this list when constructed or extended. Regular
`Pipeline` remains unrestricted for aggregation commands.

## Expressions and operands

The expression catalog includes the MongoDB 7 and 8 conversion, metadata,
vector, statistical, and time-series operators. `F`, `V`, and `S` serialize
field paths, user variables, and system variables respectively.
