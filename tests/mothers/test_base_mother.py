from sys import version_info

if version_info >= (3, 12):
    from typing import override  # pragma: no cover
else:
    from typing_extensions import override  # pragma: no cover

from collections import deque
from collections.abc import Mapping
from datetime import date, datetime, time, timedelta, tzinfo
from decimal import Decimal
from enum import Enum, IntEnum, StrEnum
from fractions import Fraction
from ipaddress import IPv4Address, IPv6Address
from pathlib import Path
from re import Pattern, escape
from typing import Protocol
from uuid import UUID
from zoneinfo import ZoneInfo

from pytest import mark, raises as assert_raises
from value_object_pattern import EnumerationValueObject, ValueObject
from value_object_pattern.models.collections import ListValueObject

from object_mother_pattern.models import BaseMother, DictMother, ListMother
from object_mother_pattern.mothers import DateMother, IntegerMother
from object_mother_pattern.mothers.dates import TimezoneMother

INVALID_TYPES = {
    int,
    float,
    complex,
    bool,
    Decimal,
    Fraction,
    str,
    bytes,
    bytearray,
    memoryview,
    list,
    tuple,
    set,
    frozenset,
    dict,
    deque,
    range,
    date,
    datetime,
    time,
    timedelta,
    ZoneInfo,
    UUID,
    IPv4Address,
    IPv6Address,
    Path,
    Pattern,
    Enum,
    object,
}


class UncheckableProtocol(Protocol):
    def method(self) -> None: ...


class ColorEnumeration(StrEnum):
    RED = 'red'


class SizeEnumeration(IntEnum):
    SMALL = 1


class Color(EnumerationValueObject[ColorEnumeration]):
    pass


class Size(EnumerationValueObject[SizeEnumeration]):
    pass


class Birthday(ValueObject[date]):
    pass


class Scores(ValueObject[dict[str, int]]):
    pass


class Names(ListValueObject[str]):
    pass


class ColorMother(BaseMother[Color]):
    @classmethod
    @override
    def create(cls, *, value: str | None = None) -> Color:
        return Color(value=value if value is not None else ColorEnumeration.RED.value)


class SizeMother(BaseMother[Size]):
    @classmethod
    @override
    def create(cls, *, value: int | None = None) -> Size:
        return Size(value=value if value is not None else SizeEnumeration.SMALL.value)


class BirthdayMother(BaseMother[Birthday]):
    @classmethod
    @override
    def create(cls, *, value: date | None = None) -> Birthday:
        return Birthday(value=value if value is not None else date(year=2000, month=1, day=1))


class ScoresMother(BaseMother[Scores]):
    @classmethod
    @override
    def create(cls, *, value: dict[str, int] | None = None) -> Scores:
        return Scores(value=value if value is not None else {'ada': 1})


class NamesMother(BaseMother[Names]):
    @classmethod
    @override
    def create(cls, *, value: list[str] | None = None) -> Names:
        return Names(value=value if value is not None else ['Ada'])


@mark.unit_testing
def test_base_mother_init_method_abstract_class() -> None:
    with assert_raises(
        expected_exception=TypeError,
        match=r"(?:Can't instantiate abstract class BaseMother with abstract method create|Can't instantiate abstract class BaseMother without an implementation for abstract method 'create')",  # noqa: E501
    ):
        BaseMother()  # type: ignore[ty:abstract-class-instantiation]


@mark.unit_testing
def test_base_mother_init_subclass_method_invalid_type() -> None:
    value = BaseMother.invalid_type(remove_types=(list, set, tuple, dict))

    with assert_raises(
        expected_exception=TypeError,
        match=r'BaseMother\[.*\] <<<.*>>> must be a type. Got <<<.*>>> type.',
    ):

        class BooleanMother(BaseMother[value]):  # type: ignore[ty:invalid-type-form]
            pass


@mark.unit_testing
def test_base_mother_init_subclass_method_without_parameterization() -> None:
    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern='BaseMother must be parameterized, e.g. "class BooleanMother(BaseMother[bool])".'),
    ):

        class BooleanMother(BaseMother):  # type: ignore[ty:missing-type-argument]
            pass


@mark.unit_testing
def test_base_mother_init_subclass_method_value_object() -> None:
    class IntegerValueObject(ValueObject[int]):
        pass

    class IntegerValueObjectMother(BaseMother[IntegerValueObject]):
        @classmethod
        @override
        def create(cls, *, value: int | None = None) -> IntegerValueObject:
            return IntegerValueObject(value=value if value is not None else 7)

    assert IntegerValueObjectMother._type is int
    result = IntegerValueObjectMother.create()
    assert isinstance(result, IntegerValueObject)
    assert result.value == 7


@mark.unit_testing
def test_base_mother_init_subclass_method_string_enumeration_value_object() -> None:
    assert ColorMother._type is str


@mark.unit_testing
def test_base_mother_init_subclass_method_integer_enumeration_value_object() -> None:
    assert SizeMother._type is int


@mark.unit_testing
def test_base_mother_init_subclass_method_non_primitive_value_object() -> None:
    assert BirthdayMother._type is date


@mark.unit_testing
def test_base_mother_init_subclass_method_generic_value_object() -> None:
    assert ScoresMother._type == dict[str, int]


@mark.unit_testing
def test_base_mother_init_subclass_method_list_value_object() -> None:
    assert NamesMother._type is list


@mark.unit_testing
def test_base_mother_invalid_type_method_generic_list_target_type() -> None:
    for _ in range(100):
        assert type(ListMother.invalid_type()) is not list


@mark.unit_testing
def test_base_mother_invalid_type_method_generic_dict_target_type() -> None:
    for _ in range(100):
        assert type(DictMother.invalid_type()) is not dict


@mark.unit_testing
def test_base_mother_invalid_type_method_only_integer_left() -> None:
    value = ColorMother.invalid_type(remove_types=INVALID_TYPES - {int})

    assert type(value) is int


@mark.unit_testing
def test_base_mother_invalid_type_method_only_float_left() -> None:
    value = ColorMother.invalid_type(remove_types=INVALID_TYPES - {float})

    assert type(value) is float


@mark.unit_testing
def test_base_mother_invalid_type_method_only_boolean_left() -> None:
    value = ColorMother.invalid_type(remove_types=INVALID_TYPES - {bool})

    assert type(value) is bool


@mark.unit_testing
def test_base_mother_invalid_type_method_only_bytes_left() -> None:
    value = ColorMother.invalid_type(remove_types=INVALID_TYPES - {bytes})

    assert type(value) is bytes


@mark.unit_testing
def test_base_mother_invalid_type_method_only_list_left() -> None:
    value = ColorMother.invalid_type(remove_types=INVALID_TYPES - {list})

    assert type(value) is list


@mark.unit_testing
def test_base_mother_invalid_type_method_only_set_left() -> None:
    value = ColorMother.invalid_type(remove_types=INVALID_TYPES - {set})

    assert type(value) is set


@mark.unit_testing
def test_base_mother_invalid_type_method_only_tuple_left() -> None:
    value = ColorMother.invalid_type(remove_types=INVALID_TYPES - {tuple})

    assert type(value) is tuple


@mark.unit_testing
def test_base_mother_invalid_type_method_only_dict_left() -> None:
    value = ColorMother.invalid_type(remove_types=INVALID_TYPES - {dict})

    assert type(value) is dict


@mark.unit_testing
def test_base_mother_invalid_type_method_only_datetime_left() -> None:
    value = ColorMother.invalid_type(remove_types=INVALID_TYPES - {datetime})

    assert type(value) is datetime


@mark.unit_testing
def test_base_mother_invalid_type_method_only_date_left() -> None:
    value = ColorMother.invalid_type(remove_types=INVALID_TYPES - {date})

    assert type(value) is date


@mark.unit_testing
def test_base_mother_invalid_type_method_only_uuid_left() -> None:
    value = ColorMother.invalid_type(remove_types=INVALID_TYPES - {UUID})

    assert type(value) is UUID


@mark.unit_testing
def test_base_mother_invalid_type_method_only_string_left() -> None:
    value = SizeMother.invalid_type(remove_types=INVALID_TYPES - {str})

    assert type(value) is str


@mark.unit_testing
def test_base_mother_invalid_type_method_only_complex_left() -> None:
    value = ColorMother.invalid_type(remove_types=INVALID_TYPES - {complex})

    assert type(value) is complex


@mark.unit_testing
def test_base_mother_invalid_type_method_only_decimal_left() -> None:
    value = ColorMother.invalid_type(remove_types=INVALID_TYPES - {Decimal})

    assert type(value) is Decimal


@mark.unit_testing
def test_base_mother_invalid_type_method_only_fraction_left() -> None:
    value = ColorMother.invalid_type(remove_types=INVALID_TYPES - {Fraction})

    assert type(value) is Fraction


@mark.unit_testing
def test_base_mother_invalid_type_method_only_bytearray_left() -> None:
    value = ColorMother.invalid_type(remove_types=INVALID_TYPES - {bytearray})

    assert type(value) is bytearray


@mark.unit_testing
def test_base_mother_invalid_type_method_only_memoryview_left() -> None:
    value = ColorMother.invalid_type(remove_types=INVALID_TYPES - {memoryview})

    assert type(value) is memoryview


@mark.unit_testing
def test_base_mother_invalid_type_method_only_frozenset_left() -> None:
    value = ColorMother.invalid_type(remove_types=INVALID_TYPES - {frozenset})

    assert type(value) is frozenset


@mark.unit_testing
def test_base_mother_invalid_type_method_only_deque_left() -> None:
    value = ColorMother.invalid_type(remove_types=INVALID_TYPES - {deque})

    assert type(value) is deque


@mark.unit_testing
def test_base_mother_invalid_type_method_only_range_left() -> None:
    value = ColorMother.invalid_type(remove_types=INVALID_TYPES - {range})

    assert type(value) is range


@mark.unit_testing
def test_base_mother_invalid_type_method_only_time_left() -> None:
    value = ColorMother.invalid_type(remove_types=INVALID_TYPES - {time})

    assert type(value) is time


@mark.unit_testing
def test_base_mother_invalid_type_method_only_timedelta_left() -> None:
    value = ColorMother.invalid_type(remove_types=INVALID_TYPES - {timedelta})

    assert type(value) is timedelta


@mark.unit_testing
def test_base_mother_invalid_type_method_only_zone_info_left() -> None:
    value = ColorMother.invalid_type(remove_types=INVALID_TYPES - {ZoneInfo})

    assert type(value) is ZoneInfo


@mark.unit_testing
def test_base_mother_invalid_type_method_only_ipv4_address_left() -> None:
    value = ColorMother.invalid_type(remove_types=INVALID_TYPES - {IPv4Address})

    assert type(value) is IPv4Address


@mark.unit_testing
def test_base_mother_invalid_type_method_only_ipv6_address_left() -> None:
    value = ColorMother.invalid_type(remove_types=INVALID_TYPES - {IPv6Address})

    assert type(value) is IPv6Address


@mark.unit_testing
def test_base_mother_invalid_type_method_only_path_left() -> None:
    value = ColorMother.invalid_type(remove_types=INVALID_TYPES - {Path})

    assert isinstance(value, Path)


@mark.unit_testing
def test_base_mother_invalid_type_method_only_pattern_left() -> None:
    value = ColorMother.invalid_type(remove_types=INVALID_TYPES - {Pattern})

    assert type(value) is Pattern


@mark.unit_testing
def test_base_mother_invalid_type_method_only_enumeration_left() -> None:
    value = ColorMother.invalid_type(remove_types=INVALID_TYPES - {Enum})

    assert isinstance(value, Enum)


@mark.unit_testing
def test_base_mother_invalid_type_method_only_object_left() -> None:
    value = ColorMother.invalid_type(remove_types=INVALID_TYPES - {object})

    assert type(value) is object


@mark.unit_testing
def test_base_mother_invalid_type_method_all_types_removed() -> None:
    with assert_raises(expected_exception=IndexError, match=escape(pattern='Cannot choose from an empty sequence')):
        ColorMother.invalid_type(remove_types=INVALID_TYPES)


@mark.unit_testing
def test_base_mother_invalid_type_method_removes_subclasses_of_target_type() -> None:
    for _ in range(200):
        assert not isinstance(TimezoneMother.invalid_type(), tzinfo)


@mark.unit_testing
def test_base_mother_invalid_type_method_removes_subclasses_of_abstract_type() -> None:
    for _ in range(200):
        assert not isinstance(ColorMother.invalid_type(remove_types=(Mapping,)), Mapping)


@mark.unit_testing
def test_base_mother_invalid_type_method_keeps_boolean_when_integer_is_removed() -> None:
    assert type(IntegerMother.invalid_type(remove_types=INVALID_TYPES - {int, bool})) is bool


@mark.unit_testing
def test_base_mother_invalid_type_method_keeps_datetime_when_date_is_removed() -> None:
    assert type(DateMother.invalid_type(remove_types=INVALID_TYPES - {date, datetime})) is datetime


@mark.unit_testing
def test_base_mother_invalid_type_method_union_in_removed_types() -> None:
    value = ColorMother.invalid_type(remove_types=(INVALID_TYPES - {bytes}) | {int | bytes})  # ty: ignore[invalid-argument-type]

    assert type(value) is bytes


@mark.unit_testing
def test_base_mother_invalid_type_method_uncheckable_protocol_in_removed_types() -> None:
    value = ColorMother.invalid_type(remove_types=(INVALID_TYPES - {bytes}) | {UncheckableProtocol})

    assert type(value) is bytes


@mark.unit_testing
def test_base_mother_invalid_type_method_never_none_callable_or_class() -> None:
    for _ in range(500):
        value = ColorMother.invalid_type()

        assert value is not None
        assert not callable(value)
