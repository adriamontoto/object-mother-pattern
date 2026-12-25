from sys import version_info

if version_info >= (3, 12):
    from typing import override  # pragma: no cover
else:
    from typing_extensions import override  # pragma: no cover

from enum import Enum, unique
from pathlib import Path
from re import escape
from typing import Any

from pytest import mark, raises as assert_raises
from value_object_pattern import ValueObject

from object_mother_pattern import BytesMother, FloatMother, IntegerMother, StringMother
from object_mother_pattern.models import BaseMother, EnumerationMother, UnionMother
from object_mother_pattern.mothers.internet import EmailAddressMother


@unique
class _Status(Enum):
    ON = 'on'
    OFF = 'off'


class _Age(ValueObject[int]):
    pass


class StatusMother(EnumerationMother[_Status]):
    pass


class AgeMother(BaseMother[_Age]):
    @classmethod
    @override
    def create(cls, *, value: Any | None = None) -> _Age:
        if value is None:
            return _Age(value=IntegerMother.create())

        if not isinstance(value, _Age):
            raise TypeError('AgeMother value must be an age.')

        return value


class PathMother(BaseMother[bytes]):
    @classmethod
    @override
    def create(cls, *, value: Any | None = None) -> Any:
        if value is not None and not isinstance(value, (bytes, Path)):
            raise TypeError('PathMother value must be bytes or a path.')

        return value or BytesMother.create()


class AnythingMother(BaseMother[int]):
    @classmethod
    @override
    def create(cls, *, value: Any | None = None) -> Any:
        return value or IntegerMother.create()


class IdentifierMother(UnionMother[IntegerMother | StringMother]):
    pass


@mark.unit_testing
def test_union_mother_creates_values_with_every_mother() -> None:
    types = {type(IdentifierMother.create()) for _ in range(200)}

    assert types == {int, str}


@mark.unit_testing
def test_union_mother_creates_values_with_every_mother_inline() -> None:
    types = {type(UnionMother[IntegerMother | StringMother].create()) for _ in range(200)}

    assert types == {int, str}


@mark.unit_testing
def test_union_mother_creates_enumeration_members_and_none() -> None:
    values = {UnionMother[StatusMother | None].create() for _ in range(200)}

    assert values == {_Status.ON, _Status.OFF, None}


@mark.unit_testing
def test_union_mother_creates_value_objects() -> None:
    types = {type(UnionMother[AgeMother | StringMother].create()) for _ in range(200)}

    assert types == {_Age, str}


@mark.unit_testing
def test_union_mother_supports_nested_union_mothers() -> None:
    types = {type(UnionMother[IdentifierMother | BytesMother].create()) for _ in range(200)}

    assert types == {int, str, bytes}


@mark.unit_testing
def test_union_mother_supports_subclasses_of_named_mothers() -> None:
    class ChildMother(IdentifierMother):
        pass

    assert type(ChildMother.create()) in (int, str)


@mark.unit_testing
def test_union_mother_returns_the_same_class_for_the_same_union() -> None:
    assert UnionMother[IntegerMother | StringMother] is UnionMother[IntegerMother | StringMother]


@mark.unit_testing
def test_union_mother_keeps_the_order_of_the_union() -> None:
    assert UnionMother[IntegerMother | StringMother] is not UnionMother[StringMother | IntegerMother]


@mark.unit_testing
def test_union_mother_creates_the_same_values_with_the_same_seed() -> None:
    try:
        UnionMother.seed(value=42)
        first = [IdentifierMother.create() for _ in range(10)]

        UnionMother.seed(value=42)
        second = [IdentifierMother.create() for _ in range(10)]
    finally:
        UnionMother.seed(value=None)

    assert first == second


@mark.unit_testing
def test_union_mother_returns_value_accepted_by_first_mother() -> None:
    value = IntegerMother.create()

    assert IdentifierMother.create(value=value) is value


@mark.unit_testing
def test_union_mother_returns_value_accepted_by_last_mother() -> None:
    value = StringMother.create()

    assert IdentifierMother.create(value=value) is value


@mark.unit_testing
def test_union_mother_rejects_value_that_no_mother_accepts() -> None:
    value = IdentifierMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'IdentifierMother value <<<{value}>>> must be accepted by one of the mothers <<<IntegerMother | StringMother>>>. Got <<<{type(value).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        IdentifierMother.create(value=value)


@mark.unit_testing
def test_union_mother_applies_the_rules_of_each_mother() -> None:
    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern='UnionMother[EmailAddressMother | None] value <<<hello>>> must be accepted by one of the mothers <<<EmailAddressMother | None>>>. Got <<<str>>> type.'),  # noqa: E501
    ):  # fmt: skip
        UnionMother[EmailAddressMother | None].create(value='hello')


@mark.unit_testing
def test_union_mother_rejects_create_without_parameterization() -> None:
    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern='UnionMother must be parameterized, e.g. "UnionMother[IntegerMother | StringMother].create()".'),  # noqa: E501
    ):  # fmt: skip
        UnionMother.create()


@mark.unit_testing
def test_union_mother_rejects_subclass_without_parameterization() -> None:
    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern='UnionMother must be parameterized, e.g. "class IdentifierMother(UnionMother[IntegerMother | StringMother])".'),  # noqa: E501
    ):  # fmt: skip

        class UnparameterizedMother(UnionMother):  # type: ignore[ty:missing-type-argument]
            pass


@mark.unit_testing
def test_union_mother_rejects_second_parameterization() -> None:
    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern='IdentifierMother is already parameterized.'),
    ):
        IdentifierMother[IntegerMother | None]


@mark.unit_testing
def test_union_mother_rejects_parameter_that_is_not_a_union() -> None:
    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'UnionMother[...] <<<{IntegerMother}>>> must be a union of mothers. Got <<<ABCMeta>>> type.'),  # noqa: E501
    ):  # fmt: skip
        UnionMother[IntegerMother]


@mark.unit_testing
def test_union_mother_rejects_types_that_are_not_mothers() -> None:
    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern="UnionMother[...] <<<<class 'int'>>>> must be a mother or None. Got <<<type>>> type."),
    ):
        UnionMother[int | StringMother]


@mark.unit_testing
def test_union_mother_invalid_type_excludes_the_types_of_every_mother() -> None:
    types = {type(IdentifierMother.invalid_type()) for _ in range(500)}

    assert types.isdisjoint({int, str})


@mark.unit_testing
def test_union_mother_invalid_type_excludes_the_types_of_nested_mothers() -> None:
    types = {type(UnionMother[IdentifierMother | StatusMother | None].invalid_type()) for _ in range(500)}

    assert types.isdisjoint({int, str, _Status, type(None)})


@mark.unit_testing
def test_union_mother_invalid_type_excludes_other_types_that_a_mother_accepts() -> None:
    types = {type(UnionMother[FloatMother | StringMother].invalid_type()) for _ in range(500)}

    assert types.isdisjoint({int, float, str})


@mark.unit_testing
def test_union_mother_invalid_type_excludes_accepted_parent_types() -> None:
    values = [UnionMother[PathMother | StringMother].invalid_type() for _ in range(500)]

    assert not any(isinstance(value, Path) for value in values)


@mark.unit_testing
def test_union_mother_invalid_type_excludes_remove_types() -> None:
    types = {type(IdentifierMother.invalid_type(remove_types=(float, bytes))) for _ in range(500)}

    assert types.isdisjoint({int, str, float, bytes})


@mark.unit_testing
def test_union_mother_invalid_type_fails_when_a_mother_accepts_every_type() -> None:
    with assert_raises(expected_exception=IndexError, match='Cannot choose from an empty sequence'):
        UnionMother[AnythingMother | StringMother].invalid_type()
