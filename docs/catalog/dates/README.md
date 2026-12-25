# Date And Time Mothers

Date and time mothers generate `date`, `datetime`, timezone, and string date/time values for tests.

Range boundaries use standard-library calendar-year arithmetic. Shifting February 29 to a non-leap year clamps the day to February 28, including century shifts such as 2000 to 1900. Datetime boundaries retain UTC normalization. These helpers do not require `python-dateutil`. The package requires Faker 36.1 or newer, whose runtime dependencies no longer include `python-dateutil`.

## Imports

```python
from object_mother_pattern import DateMother, DatetimeMother, StringDateMother, StringDatetimeMother
from object_mother_pattern.mothers.dates import (
    CronExpressionMother,
    DurationMother,
    StringTimeMother,
    StringTimezoneMother,
    TimeMother,
    TimezoneMother,
)
```

## Catalog

| Mother | Typical Uses |
| --- | --- |
| `DateMother` | Valid dates, range-bound dates, and dates outside a range. |
| `DatetimeMother` | Valid datetimes, range-bound datetimes, and datetimes outside a range. |
| `StringDateMother` | Date strings for parser and API-boundary tests. |
| `StringDatetimeMother` | Datetime strings for parser and API-boundary tests. |
| `TimezoneMother` | Timezone objects. |
| `StringTimezoneMother` | Timezone names as strings. |
| `TimeMother` | `time` values without timezone, inside an optional range. |
| `StringTimeMother` | ISO 8601 time strings without timezone. |
| `DurationMother` | `timedelta` values with ranges and sign helpers. |
| `CronExpressionMother` | Five-field cron expressions such as `*/15 8-18 * * 1,3,5`. |

## Helpers

| Mother | Helpers |
| --- | --- |
| `DateMother`, `DatetimeMother` | `create()`, `out_of_range()` |
| `StringDateMother`, `StringDatetimeMother` | `create()`, `out_of_range()`, `invalid_value()` |
| `TimeMother`, `TimezoneMother`, `StringTimezoneMother` | `create()` |
| `StringTimeMother`, `CronExpressionMother` | `create()`, `invalid_value()` |
| `DurationMother` | `create()`, `positive()`, `positive_or_zero()`, `negative()`, `negative_or_zero()` |

## Example

```python
from datetime import date

from object_mother_pattern import DateMother

value = DateMother.create(
    start_date=date(year=2026, month=1, day=1),
    end_date=date(year=2026, month=12, day=31),
)
outside = DateMother.out_of_range(
    start_date=date(year=2026, month=1, day=1),
    end_date=date(year=2026, month=12, day=31),
)
```

## Guidance

- Prefer explicit dates when behavior depends on today, age, ordering, or calendar boundaries.
- Use generated range values to exercise invariants.
- Use out-of-range helpers for negative-path validation tests.
- Keep timezone tests explicit when daylight saving or offset behavior matters.
