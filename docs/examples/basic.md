---
description: Basic Mongo Aggro examples for filtering, grouping, sorting, paging, arrays, and computed fields.
---

# Basic Examples

This page shows basic examples of common aggregation patterns using Mongo Aggro.

## Filtering and Sorting

### Get Active Users Sorted by Date

```python
from mongo_aggro import F, Pipeline, Match, Sort, Limit, DESCENDING

pipeline = Pipeline([
    Match(query={"status": "active"}),
    Sort(fields={"createdAt": DESCENDING}),
    Limit(count=100),
])

# Pass pipeline directly - no to_list() needed!
results = collection.aggregate(pipeline)
```

### Filter with Multiple Conditions

```python
from mongo_aggro import Pipeline, Match, Project

pipeline = Pipeline([
    Match(query={
        "status": "active",
        "age": {"$gte": 18, "$lte": 65},
        "country": {"$in": ["US", "UK", "CA"]},
    }),
    Project(fields={
        "_id": 0,
        "name": 1,
        "email": 1,
        "country": 1,
    }),
])
```

## Grouping and Aggregation

### Count by Category

```python
from mongo_aggro import F, Pipeline, Group, Sort, Sum, DESCENDING

pipeline = Pipeline([
    Group(id=F("category"), count=Sum(1)),
    Sort(fields={"count": DESCENDING}),
])
```

### Sales Summary by Product

```python
from mongo_aggro import (
    F, Pipeline, Match, Group, Sort,
    Sum, Avg, DESCENDING
)

pipeline = Pipeline([
    Match(query={"status": "completed"}),
    Group(
        id=F("productId"),
        totalSales=Sum(F("amount")),
        quantity=Sum(F("qty")),
        avgPrice=Avg(field="price"),
    ),
    Sort(fields={"totalSales": DESCENDING}),
])
```

### Group by Multiple Fields

```python
from mongo_aggro import F, Pipeline, Group, Sort, Sum, DESCENDING

pipeline = Pipeline([
    Group(
        id={"year": F("year"), "month": F("month")},
        total=Sum(F("amount")),
    ),
    Sort(fields={"_id.year": DESCENDING, "_id.month": DESCENDING}),
])
```

## Working with Arrays

### Unwind and Count

```python
from mongo_aggro import F, Pipeline, Unwind, Group, Sort, Sum, DESCENDING

pipeline = Pipeline([
    Unwind(path="tags"),
    Group(id=F("tags"), count=Sum(1)),
    Sort(fields={"count": DESCENDING}),
])
```

### Flatten Nested Arrays

```python
from mongo_aggro import F, Pipeline, Match, Unwind, Project

pipeline = Pipeline([
    Match(query={"status": "active"}),
    Unwind(path="items"),
    Project(fields={
        "orderId": F("_id"),
        "itemName": F("items.name"),
        "itemPrice": F("items.price"),
    }),
])
```

## Pagination

### Basic Pagination

```python
from mongo_aggro import Pipeline, Match, Sort, Skip, Limit, DESCENDING

page = 2
page_size = 20

pipeline = Pipeline([
    Match(query={"status": "active"}),
    Sort(fields={"createdAt": DESCENDING}),
    Skip(count=(page - 1) * page_size),
    Limit(count=page_size),
])
```

### Pagination with Total Count

```python
from mongo_aggro import (
    Pipeline, Match, Facet, Sort, Skip, Limit, Count, DESCENDING
)

page = 2
page_size = 20

pipeline = Pipeline([
    Match(query={"status": "active"}),
    Facet(pipelines={
        "data": Pipeline([
            Sort(fields={"createdAt": DESCENDING}),
            Skip(count=(page - 1) * page_size),
            Limit(count=page_size),
        ]),
        "total": Pipeline([
            Count(field="count"),
        ]),
    }),
])
```

## Field Transformation

### Rename Fields

```python
from mongo_aggro import F, Pipeline, Project

pipeline = Pipeline([
    Project(fields={
        "_id": 0,
        "userId": F("_id"),
        "fullName": F("name"),
        "emailAddress": F("email"),
    }),
])
```

### Computed Fields

```python
from mongo_aggro import F, Pipeline, AddFields, Project

pipeline = Pipeline([
    AddFields(fields={
        "totalPrice": F("price") * F("quantity"),
        "discountedPrice": {
            "$subtract": [
                F("price") * F("quantity"),
                F("discount"),
            ]
        },
    }),
    Project(fields={
        "name": 1,
        "totalPrice": 1,
        "discountedPrice": 1,
    }),
])
```

## Conditional Logic

### Using $cond

```python
from mongo_aggro import F, Pipeline, AddFields

pipeline = Pipeline([
    AddFields(fields={
        "status": {
            "$cond": {
                "if": F("score") >= 70,
                "then": "pass",
                "else": "fail"
            }
        }
    }),
])
```

### Using $switch

```python
from mongo_aggro import F, Pipeline, AddFields

pipeline = Pipeline([
    AddFields(fields={
        "grade": {
            "$switch": {
                "branches": [
                    {"case": F("score") >= 90, "then": "A"},
                    {"case": F("score") >= 80, "then": "B"},
                    {"case": F("score") >= 70, "then": "C"},
                    {"case": F("score") >= 60, "then": "D"},
                ],
                "default": "F"
            }
        }
    }),
])
```
