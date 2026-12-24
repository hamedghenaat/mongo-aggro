# Changelog

## 0.3.2

- Added direct named accumulator arguments to `Group`, such as
  `Group(id=F("customer"), total=Sum(F("amount")))`.
- Preserved the existing `accumulators=` mapping and raw dictionary forms.
- Added positional field and literal operands for `Sum`.
- Updated grouping documentation to use `F` field references and cover every
  accumulator class.

## 0.3.1

- Added implicit serialization so stages, expressions, accumulators, and
  update steps can be passed directly to PyMongo-compatible APIs.
- Added MongoDB 7 and 8 compatibility metadata for stages and expressions.
- Added typed aggregation stages, update steps, operands, operators, and
  documentation examples.
- Added Poetry 2 and uv project metadata with a committed `uv.lock` file.
