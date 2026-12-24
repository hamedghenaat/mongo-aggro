---
description: Use typed MongoDB accumulator classes inside Group with named keyword outputs and backward-compatible mappings.
---

# Accumulators

Accumulators are used within the `$group` stage to compute values across
grouped documents. Mongo Aggro provides typed accumulator classes with
IDE autocomplete and validation.

## Using Accumulators

`Group` accepts typed accumulators directly as named keyword arguments. The
keyword becomes the output field name, so you do not need to repeat `name=`.

```python
from mongo_aggro import F, Group, Sum

group = Group(
    id=F("customer"),
    total=Sum(F("amount")),
    count=Sum(1),
)

group.model_dump()
# {"$group": {"_id": "$customer", "total": {"$sum": "$amount"},
#              "count": {"$sum": 1}}}
```

This form is equivalent to the legacy `accumulators=` mapping. Both raw MongoDB
dictionaries and typed accumulator instances remain supported.

### With `merge_accumulators()`

Use typed accumulator classes for better IDE support and validation:

```python
from mongo_aggro import F, Group, Sum, Avg, Max, Min, merge_accumulators

Group(
    id=F("category"),
    accumulators=merge_accumulators(
        Sum(name="totalSales", field="amount"),
        Avg(name="avgSale", field="amount"),
        Max(name="maxSale", field="amount"),
        Min(name="minSale", field="amount"),
    )
)
```

## Every accumulator in one group

The following example shows every accumulator class provided by
`mongo_aggro.accumulators`. Named keyword arguments assign each output field.

```python
from mongo_aggro import (
    Accumulate,
    AddToSet,
    Avg,
    BottomN,
    Count_,
    First,
    FirstN,
    Group,
    Last,
    LastN,
    Max,
    MaxN,
    MergeObjects,
    Min,
    MinN,
    Push,
    StdDevPop,
    StdDevSamp,
    Sum,
    TopN,
)

group = Group(
    id=F("customer"),
    total=Sum(field="amount"),
    average=Avg(field="amount"),
    minimum=Min(field="amount"),
    maximum=Max(field="amount"),
    first=First(field="createdAt"),
    last=Last(field="createdAt"),
    items=Push(field="item"),
    tags=AddToSet(field="tag"),
    population_std=StdDevPop(field="amount"),
    sample_std=StdDevSamp(field="amount"),
    document_count=Count_(),
    metadata=MergeObjects(field="metadata"),
    custom=Accumulate(
        init="function() { return 0; }",
        accumulate="function(state, value) { return state + value; }",
        merge="function(left, right) { return left + right; }",
        accumulate_args=[F("amount")],
    ),
    top=TopN(n=3, sort_by={"score": -1}, output="$item"),
    bottom=BottomN(n=3, sort_by={"score": 1}, output="$item"),
    first_three=FirstN(n=3, input="$item"),
    last_three=LastN(n=3, input="$item"),
    highest_three=MaxN(n=3, input="$score"),
    lowest_three=MinN(n=3, input="$score"),
)
```

`Sum(F("amount"))` and `Sum(1)` are shorthand for the field and literal
forms. Other accumulators keep their explicit arguments because their options
are different. For example, `TopN` needs `n`, `sort_by`, and `output`.

If an accumulator is supplied through `accumulators={...}`, an unnamed typed
accumulator inherits the mapping key as its output name:

```python
Group(
    id=F("customer"),
    accumulators={"total": Sum(F("amount"))},
)
```

### Raw Dictionary

For simple cases, raw dicts work too:

```python
Group(
    id=F("category"),
    accumulators={
        "totalSales": {"$sum": F("amount")},
        "avgSale": {"$avg": F("amount")},
    }
)
```

## Basic Accumulators

### Sum

Sums values or counts documents.

```python
from mongo_aggro import F, Sum

# Sum a field
Sum(name="total", operand=F("amount"))
# {"total": {"$sum": "$amount"}}

# Count documents
Sum(name="count", value=1)
# {"count": {"$sum": 1}}
```

### Avg

Calculates the average of values.

```python
from mongo_aggro import Avg

Avg(name="average", field="price")
# {"average": {"$avg": "$price"}}
```

### Min / Max

Gets minimum or maximum values.

```python
from mongo_aggro import Min, Max

Min(name="lowestPrice", field="price")
# {"lowestPrice": {"$min": "$price"}}

Max(name="highestPrice", field="price")
# {"highestPrice": {"$max": "$price"}}
```

### First / Last

Gets the first or last value in each group.

```python
from mongo_aggro import First, Last

First(name="firstOrder", field="orderId")
# {"firstOrder": {"$first": "$orderId"}}

Last(name="lastOrder", field="orderId")
# {"lastOrder": {"$last": "$orderId"}}
```

## Array Accumulators

### Push

Adds values to an array.

```python
from mongo_aggro import F, Push

# Push field values
Push(name="items", field="itemName")
# {"items": {"$push": "$itemName"}}

# Push expressions
Push(
    name="orderDetails",
    expression={"id": F("orderId"), "amount": F("total")},
)
# {"orderDetails": {"$push": {"id": "$orderId", "amount": "$total"}}}
```

### AddToSet

Adds unique values to an array.

```python
from mongo_aggro import AddToSet

AddToSet(name="uniqueTags", field="tag")
# {"uniqueTags": {"$addToSet": "$tag"}}
```

## Statistical Accumulators

### StdDevPop / StdDevSamp

Calculates standard deviation.

```python
from mongo_aggro import StdDevPop, StdDevSamp

# Population standard deviation
StdDevPop(name="stdDev", field="score")
# {"stdDev": {"$stdDevPop": "$score"}}

# Sample standard deviation
StdDevSamp(name="sampleStdDev", field="score")
# {"sampleStdDev": {"$stdDevSamp": "$score"}}
```

## Count Accumulator

### Count_

Counts documents in each group.

```python
from mongo_aggro import Count_

Count_(name="documentCount")
# {"documentCount": {"$count": {}}}
```

!!! note
    The class is named `Count_` (with underscore) to avoid conflict with the `Count` stage.

## Object Accumulators

### MergeObjects

Merges documents into a single document.

```python
from mongo_aggro import MergeObjects

MergeObjects(name="combined", field="metadata")
# {"combined": {"$mergeObjects": "$metadata"}}
```

## N-Value Accumulators

### TopN / BottomN

Gets top or bottom N values based on sort order.

```python
from mongo_aggro import TopN, BottomN

TopN(
    name="top3Products",
    n=3,
    sort_by={"sales": -1},
    output="$productName"
)
# {"top3Products": {"$topN": {"n": 3, "sortBy": {"sales": -1}, "output": "$productName"}}}

BottomN(
    name="bottom3Products",
    n=3,
    sort_by={"sales": -1},
    output="$productName"
)
```

### FirstN / LastN

Gets first or last N values.

```python
from mongo_aggro import FirstN, LastN

FirstN(name="first5", n=5, input="$item")
# {"first5": {"$firstN": {"n": 5, "input": "$item"}}}

LastN(name="last5", n=5, input="$item")
# {"last5": {"$lastN": {"n": 5, "input": "$item"}}}
```

### MaxN / MinN

Gets N maximum or minimum values.

```python
from mongo_aggro import MaxN, MinN

MaxN(name="top3Scores", n=3, input="$score")
# {"top3Scores": {"$maxN": {"n": 3, "input": "$score"}}}

MinN(name="lowest3Scores", n=3, input="$score")
# {"lowest3Scores": {"$minN": {"n": 3, "input": "$score"}}}
```

## Complete Example

```python
from mongo_aggro import (
    F, Pipeline, Match, Group, Sort, Limit,
    Sum, Avg, Max, Min, First, Last, Push, Count_,
)

pipeline = Pipeline([
    Match(query={"status": "completed", "year": 2024}),
    Group(
        id=F("category"),
        totalRevenue=Sum(F("amount")),
        avgOrderValue=Avg(field="amount"),
        largestOrder=Max(field="amount"),
        smallestOrder=Min(field="amount"),
        firstOrderDate=First(field="orderDate"),
        lastOrderDate=Last(field="orderDate"),
        allOrderIds=Push(field="orderId"),
        orderCount=Count_(),
    ),
    Sort(fields={"totalRevenue": -1}),
    Limit(count=10),
])
```
