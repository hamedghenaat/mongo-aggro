---
description: API reference for Pipeline, UpdatePipeline, and automatic nested serialization in Mongo Aggro.
---

# Pipeline API

Use `len(pipeline)` to check the number of stages and
`for stage in pipeline` to iterate over their MongoDB representations. The
pipeline can be passed directly to a driver's aggregation method.

::: mongo_aggro.Pipeline
    options:
      show_root_heading: true
      show_source: true
      members:
        - __init__
        - add_stage
        - to_list
        - with_sort
        - extend
        - extend_raw
