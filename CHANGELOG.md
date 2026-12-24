# Changelog

## 0.3.2

- Added direct named accumulator arguments to `Group`, such as
  `Group(id=F("customer"), total=Sum(F("amount")))`.
- Preserved the existing `accumulators=` mapping and raw dictionary forms.
- Added positional field and literal operands for `Sum`.
- Updated grouping documentation to use `F` field references and cover every
  accumulator class.
- Improved documentation discovery with canonical links, structured metadata,
  `llms.txt`, and richer project metadata.
- Added project links and changelog metadata to the published documentation.
- Updated CI to tolerate already-existing PyPI artifacts during releases.

## 0.3.1

- Added implicit serialization so stages, expressions, accumulators, and
  update steps can be passed directly to PyMongo-compatible APIs.
- Added MongoDB 7 and 8 compatibility metadata, update pipelines, and stage
  metadata options.
- Added extended expression operators, projection operators, and update
  modifiers.
- Exposed the aggregation pipeline alias and documented compatibility and
  operator APIs.
- Added Poetry 2 and uv project metadata with a committed `uv.lock` file.
- Bumped the release metadata and refreshed the documentation links.

## Earlier history

### 0.2.0 foundation

- Reorganized expressions, stages, and operators into categorized subpackages.
- Introduced the `BaseStage` protocol and reorganized the test suite.
- Added the expressions guide and refreshed the project documentation.

### 0.1.x foundation

- Added ODM integrations, pagination support, and CI/CD workflows for the
  package and documentation.
- Added Python expression overloading, arithmetic, conditional, string, array,
  date, type conversion, set, object, variable, window, encrypted-string,
  trigonometric, bitwise, and date-part expressions.
- Added the initial aggregation stages and query predicate operators.
