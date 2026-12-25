# Usage Guide

Object Mother Pattern helps tests express data intent without repeating setup boilerplate. Mothers are regular Python classes with class methods, so they work naturally in pytest fixtures, factories, parameterized tests, and object mother helpers in downstream projects.

## Generate Valid Values

```python
from object_mother_pattern import IntegerMother, StringMother

identifier = IntegerMother.positive()
name = StringMother.titlecase(min_length=6, max_length=24)
```

Use generated values when the test only needs a value that satisfies a type or invariant.

## Validate Explicit Values

```python
from object_mother_pattern import StringMother

value = StringMother.create(value='known-value')

assert value == 'known-value'
```

This pattern is useful when you want exact test data while still exercising the mother validation rules.

## Generate Negative Cases

```python
from pytest import raises

from object_mother_pattern import IntegerMother

with raises(TypeError):
    IntegerMother.create(value=IntegerMother.invalid_type())
```

Use `invalid_type()` for type-validation branches. Use domain helpers such as `out_of_range()` for value-validation branches.

## Compose Lists And Dictionaries

Collection mothers accept callables, so they can compose existing mothers:

```python
from object_mother_pattern import IntegerMother, StringMother
from object_mother_pattern.models import DictMother, ListMother

numbers = ListMother.of_length(length=3, item_mother=IntegerMother.positive)

payload = DictMother.of_length(
    length=2,
    key_mother=lambda: StringMother.lowercase(min_length=4, max_length=8),
    value_mother=IntegerMother.create,
)
```

Dictionary keys must be hashable and unique enough to satisfy the requested length.

## Work With Enums

Use `EnumerationMother` to create small enum mothers:

```python
from enum import Enum, unique

from object_mother_pattern.models import EnumerationMother


@unique
class Status(Enum):
    DRAFT = 'draft'
    PUBLISHED = 'published'
    ARCHIVED = 'archived'


class StatusMother(EnumerationMother[Status]):
    pass


status = StatusMother.create(exclude={Status.ARCHIVED})
```

`create(value=...)` validates that the provided value belongs to the configured enum.

## Combine Mothers

Use `UnionMother` to create values with any of the mothers of a union, inline or as a named mother:

```python
from object_mother_pattern import IntegerMother, StringMother
from object_mother_pattern.models import UnionMother

value = UnionMother[IntegerMother | StringMother].create()


class IdentifierMother(UnionMother[IntegerMother | StringMother]):
    pass


identifier = IdentifierMother.create()
```

`create()` selects a random mother. `create(value=...)` returns the result of the first mother that accepts the value, and raises `TypeError` when none does. The union can contain `None`, enumeration mothers, custom mothers and other union mothers. `value=None` always asks for a random value. Type checkers see the result as `Any`.

## Create A Custom Mother

New mothers should subclass `BaseMother[T]` and follow the local convention:

```python
from random import randint

from value_object_pattern.usables import PositiveIntegerValueObject

from object_mother_pattern.models import BaseMother


class PositiveIntegerMother(BaseMother[int]):
    @classmethod
    def create(cls, *, value: int | None = None) -> int:
        if value is not None:
            PositiveIntegerValueObject(value=value, title=cls.__name__)

            return value

        return randint(a=1, b=100)
```

Custom mothers should validate explicit values the same way they validate generated values.

The mothers validate with [`value-object-pattern`](https://github.com/adriamontoto/value-object-pattern) value objects. Errors name the mother, the argument, and the received value:

```text
TypeError: IntegerMother min <<<a>>> must be an integer. Got <<<str>>> type.
ValueError: PhoneNumberMother value <<<hello>>> is not a valid Spanish phone number.
```

## Errors

| Error | When it is raised |
| --- | --- |
| `TypeError` | An argument has the wrong Python type. |
| `TypeError` | An option such as `string_case` or `mac_format` is not a member of its enum or the string value of one. |
| `ValueError` | An explicit `value` has the right type but not a valid format. |
| `ValueError` | An argument is outside its limits, such as `min_length=-1` or `min=5` with `max=1`. |
| `ValueError` | `brand`, `plate_type`, `country_code`, `host_type` or `exclude_versions` is not a supported option. |
| `ValueError` | `exclude` leaves no option, or no valid value fits the arguments. |

`CreditCardMother` and `DiscoverCreditCardMother` check only that an explicit `value` is a string. The `Raises` section of each method lists its errors.

## Usage Checklist

- Prefer exact values for exact string, serialization, or snapshot assertions.
- Prefer generated values for invariant-based tests.
- Keep random data out of assertions unless the assertion checks the invariant, not the exact output.
- Use existing mothers before adding new helpers.
- Put new mothers in the closest existing category.

