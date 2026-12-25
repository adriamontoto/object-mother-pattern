# Primitive Mothers

Primitive mothers generate small scalar values for tests. They are best used when a test needs a value with a shape or boundary condition, not a specific domain fixture.

## Imports

```python
from object_mother_pattern import BooleanMother, BytesMother, FloatMother, IntegerMother, StringMother
```

## Catalog

| Mother | Typical Uses |
| --- | --- |
| `BooleanMother` | Random boolean values and explicit boolean validation. |
| `BytesMother` | Byte strings with optional length controls. |
| `FloatMother` | Floats with ranges, decimals, sign helpers, and out-of-range values. |
| `IntegerMother` | Integers with ranges, sign helpers, parity helpers, and out-of-range values. |
| `StringMother` | Strings with length, alphabet, casing, numeric, whitespace, and invalid helpers. |

## Helpers

| Mother | Helpers |
| --- | --- |
| `BooleanMother` | `create(probability_true=...)`, `true()`, `false()` |
| `BytesMother` | `create()`, `empty()`, `of_length()` |
| `FloatMother` | `create()`, `positive()`, `positive_or_zero()`, `negative()`, `negative_or_zero()`, `out_of_range()` |
| `IntegerMother` | `create()`, `positive()`, `positive_or_zero()`, `negative()`, `negative_or_zero()`, `even()`, `odd()`, `out_of_range()` |

`StringMother` groups its helpers by purpose:

| Purpose | Helpers |
| --- | --- |
| Length | `create()`, `empty()`, `of_length()` |
| Letter case | `lowercase()`, `uppercase()`, `titlecase()`, `mixedcase()` |
| Characters | `alpha()`, `alphanumeric()`, `numeric()` |
| Naming style | `snake_case()`, `screaming_snake_case()`, `kebab_case()`, `camel_case()`, `pascal_case()` |
| Encodings | `hexadecimal()` and its alias `base16()`, `base32()`, `base36()`, `base56()`, `base58()`, `base64()` |
| Invalid values | `not_trimmed()`, `invalid_value()` |

## String Case

`StringCase` is an enum with the members `LOWERCASE`, `UPPERCASE` and `MIXEDCASE`. Mothers with a `string_case` argument accept a member or its string value, such as `'uppercase'`. Without `string_case`, they pick a random case.

```python
from object_mother_pattern import StringCase
from object_mother_pattern.mothers.people import FullNameMother

name = FullNameMother.create(string_case=StringCase.UPPERCASE)

assert name.isupper()
```

## Examples

```python
from object_mother_pattern import IntegerMother, StringMother

identifier = IntegerMother.positive()
code = StringMother.uppercase(min_length=3, max_length=8)
invalid_name = StringMother.invalid_type()
```

## Guidance

- Use explicit `value=` when the assertion depends on exact output.
- Use random generated values when the test only cares about type or invariant.
- Use `invalid_type()` for type-error branches and range helpers for value-error branches.
- Keep generated random strings out of snapshots and exact serialization assertions.
