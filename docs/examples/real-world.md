---
description: Real-world typed MongoDB pipeline patterns built with Mongo Aggro and Pydantic models.
---

# Real-World Use Cases

This page demonstrates real-world aggregation pipelines for common business
scenarios.

## E-Commerce Analytics

### Sales Dashboard

```python
from mongo_aggro import (
    Pipeline, Match, Unwind, Group, Sort, Limit, Project,
    F, Sum, Avg, Max, Min, Count_, DESCENDING
)

def get_sales_dashboard(start_date: str, end_date: str):
    """Get sales metrics for a date range."""
    return Pipeline([
        Match(query={
            "orderDate": {"$gte": start_date, "$lte": end_date},
            "status": {"$in": ["completed", "shipped"]},
        }),
        Unwind(path="items"),
        Group(
            id=F("items.productId"),
            totalRevenue=Sum(F("items.subtotal")),
            unitsSold=Sum(F("items.quantity")),
            avgPrice=Avg(field="items.price"),
            orderCount=Count_(),
        ),
        Sort(fields={"totalRevenue": DESCENDING}),
        Limit(count=20),
        Project(fields={
            "_id": 0,
            "productId": F("_id"),
            "totalRevenue": {"$round": ["$totalRevenue", 2]},
            "unitsSold": 1,
            "avgPrice": {"$round": ["$avgPrice", 2]},
            "orderCount": 1,
        }),
    ])
```

### Customer Lifetime Value

```python
from mongo_aggro import (
    F, Pipeline, Match, Group, Sort, Project, Sum, Avg, Min, Max, DESCENDING
)

def calculate_customer_ltv():
    """Calculate customer lifetime value."""
    return Pipeline([
        Match(query={"status": "completed"}),
        Group(
            id=F("customerId"),
            totalSpent=Sum(F("total")),
            orderCount=Sum(1),
            avgOrderValue=Avg(field="total"),
            firstOrder=Min(field="orderDate"),
            lastOrder=Max(field="orderDate"),
        ),
        Project(fields={
            "_id": 0,
            "customerId": F("_id"),
            "totalSpent": {"$round": ["$totalSpent", 2]},
            "orderCount": 1,
            "avgOrderValue": {"$round": ["$avgOrderValue", 2]},
            "customerSince": "$firstOrder",
            "lastActive": "$lastOrder",
            "daysSinceFirstOrder": {
                "$divide": [
                    {"$subtract": ["$$NOW", "$firstOrder"]},
                    86400000  # ms per day
                ]
            },
        }),
        Sort(fields={"totalSpent": DESCENDING}),
    ])
```

### Cart Abandonment Analysis

```python
from mongo_aggro import (
    F, Pipeline, Match, Lookup, Group, Project, Unwind, Sort, Sum, Avg,
    DESCENDING
)

def analyze_cart_abandonment():
    """Analyze abandoned carts."""
    return Pipeline([
        Match(query={
            "status": "abandoned",
            "createdAt": {"$gte": "2024-01-01"},
        }),
        Lookup(
            from_collection="users",
            local_field="userId",
            foreign_field="_id",
            as_field="user"
        ),
        Unwind(path="user"),
        Group(
            id={
                "reason": F("abandonmentReason"),
                "userType": F("user.type"),
            },
            count=Sum(1),
            avgCartValue=Avg(field="cartTotal"),
            totalLostRevenue=Sum(F("cartTotal")),
        ),
        Project(fields={
            "_id": 0,
            "reason": F("_id.reason"),
            "userType": F("_id.userType"),
            "count": 1,
            "avgCartValue": {"$round": ["$avgCartValue", 2]},
            "totalLostRevenue": {"$round": ["$totalLostRevenue", 2]},
        }),
        Sort(fields={"totalLostRevenue": DESCENDING}),
    ])
```

## User Analytics

### User Engagement Metrics

```python
from mongo_aggro import (
    F, Pipeline, Match, Group, Sort, Project, Facet, Count, Limit, Sum,
    AddToSet, ASCENDING, DESCENDING
)

def get_user_engagement(date: str):
    """Get daily user engagement metrics."""
    return Pipeline([
        Match(query={"date": date}),
        Facet(pipelines={
            "byActivity": Pipeline([
                Group(
                    id=F("activityType"),
                    count=Sum(1),
                    uniqueUsers=AddToSet(field="userId"),
                ),
                Project(fields={
                    "activity": F("_id"),
                    "count": 1,
                    "uniqueUsers": {"$size": "$uniqueUsers"},
                }),
            ]),
            "byHour": Pipeline([
                Group(
                    id={"$hour": F("timestamp")},
                    count=Sum(1),
                ),
                Sort(fields={"_id": ASCENDING}),
            ]),
            "topUsers": Pipeline([
                Group(
                    id=F("userId"),
                    activityCount=Sum(1),
                ),
                Sort(fields={"activityCount": DESCENDING}),
                Limit(count=10),
            ]),
        }),
    ])
```

### Cohort Retention Analysis

```python
from mongo_aggro import (
    F, Pipeline, Match, AddFields, Group, Sort, Lookup, Unwind, AddToSet,
    ASCENDING
)

def cohort_retention(cohort_month: str):
    """Analyze retention for a signup cohort."""
    return Pipeline([
        Match(query={
            "signupMonth": cohort_month,
        }),
        Lookup(
            from_collection="activities",
            local_field="_id",
            foreign_field="userId",
            as_field="activities"
        ),
        Unwind(path="activities", preserve_null_and_empty=True),
        AddFields(fields={
            "monthsSinceSignup": {
                "$dateDiff": {
                    "startDate": F("signupDate"),
                    "endDate": F("activities.date"),
                    "unit": "month"
                }
            }
        }),
        Group(
            id=F("monthsSinceSignup"),
            activeUsers=AddToSet(field="_id"),
        ),
        Project(fields={
            "month": F("_id"),
            "activeCount": {"$size": "$activeUsers"},
        }),
        Sort(fields={"month": ASCENDING}),
    ])
```

## Financial Reporting

### Monthly Revenue Report

```python
from mongo_aggro import F, Pipeline, Match, Group, Sort, Project, Sum, Avg, ASCENDING

def monthly_revenue_report(year: int):
    """Generate monthly revenue report."""
    return Pipeline([
        Match(query={
            "status": "completed",
            "orderDate": {
                "$gte": f"{year}-01-01",
                "$lt": f"{year + 1}-01-01",
            },
        }),
        Group(
            id={
                "year": {"$year": F("orderDate")},
                "month": {"$month": F("orderDate")},
            },
            revenue=Sum(F("total")),
            orders=Sum(1),
            avgOrderValue=Avg(field="total"),
        ),
        Sort(fields={"_id.year": ASCENDING, "_id.month": ASCENDING}),
        Project(fields={
            "_id": 0,
            "year": F("_id.year"),
            "month": F("_id.month"),
            "revenue": {"$round": ["$revenue", 2]},
            "orders": 1,
            "avgOrderValue": {"$round": ["$avgOrderValue", 2]},
        }),
    ])
```

### Expense Categorization

```python
from mongo_aggro import F, Pipeline, Match, Group, Sort, Bucket

def expense_report(department: str, year: int):
    """Categorize expenses by amount ranges."""
    return Pipeline([
        Match(query={
            "department": department,
            "year": year,
            "status": "approved",
        }),
        Bucket(
            group_by=F("amount"),
            boundaries=[0, 100, 500, 1000, 5000, 10000],
            default="Large",
            output={
                "count": {"$sum": 1},
                "total": {"$sum": "$amount"},
                "expenses": {
                    "$push": {
                        "description": F("description"),
                        "amount": F("amount"),
                    }
                },
            }
        ),
    ])
```

## Inventory Management

### Low Stock Alert

```python
from mongo_aggro import (
    F, Pipeline, Match, Lookup, Project, Sort, AddFields, Group, Sum,
    ASCENDING
)

def get_low_stock_products(threshold: int = 10):
    """Find products with low stock."""
    return Pipeline([
        Match(query={
            "quantity": {"$lte": threshold},
            "status": "active",
        }),
        Lookup(
            from_collection="orders",
            let={"productId": F("_id")},
            pipeline=Pipeline([
                Match(query={
                    "$expr": {"$eq": ["$productId", "$$productId"]},
                    "status": "pending",
                }),
                Group(id=None, pendingQty=Sum(F("quantity"))),
            ]),
            as_field="pendingOrders"
        ),
        Project(fields={
            "name": 1,
            "sku": 1,
            "currentStock": F("quantity"),
            "pendingOrders": {
                "$ifNull": [
                    {"$arrayElemAt": ["$pendingOrders.pendingQty", 0]},
                    0
                ]
            },
            "reorderPoint": "$minQuantity",
        }),
        AddFields(fields={
            "availableStock": {
                "$subtract": ["$currentStock", "$pendingOrders"]
            },
            "needsReorder": {
                "$lte": [
                    {"$subtract": ["$currentStock", "$pendingOrders"]},
                    F("reorderPoint")
                ]
            },
        }),
        Match(query={"needsReorder": True}),
        Sort(fields={"availableStock": ASCENDING}),
    ])
```

## Log Analysis

### Error Rate by Endpoint

```python
from mongo_aggro import F, Pipeline, Match, Group, Sort, Project, Sum, Avg, DESCENDING

def error_rate_by_endpoint(start_time: str, end_time: str):
    """Calculate error rates by API endpoint."""
    return Pipeline([
        Match(query={
            "timestamp": {"$gte": start_time, "$lte": end_time},
        }),
        Group(
            id=F("endpoint"),
            totalRequests=Sum(1),
            avgResponseTime=Avg(field="responseTime"),
            accumulators={
                "errors": {
                    "$sum": {
                        "$cond": [F("statusCode") >= 400, 1, 0]
                    }
                }
            },
        ),
        Project(fields={
            "_id": 0,
            "endpoint": F("_id"),
            "totalRequests": 1,
            "errors": 1,
            "errorRate": {
                "$round": [
                    {"$multiply": [
                        {"$divide": ["$errors", "$totalRequests"]},
                        100
                    ]},
                    2
                ]
            },
            "avgResponseTime": {"$round": ["$avgResponseTime", 2]},
        }),
        Sort(fields={"errorRate": DESCENDING}),
    ])
```
