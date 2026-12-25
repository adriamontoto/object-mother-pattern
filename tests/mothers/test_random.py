import random
from collections.abc import Iterator
from datetime import UTC, datetime, timedelta
from itertools import pairwise
from re import escape
from typing import Any
from uuid import RFC_4122

from pytest import MonkeyPatch, fixture, mark, raises as assert_raises

from object_mother_pattern.models import BaseMother
from object_mother_pattern.models._random import SEED_ENVIRONMENT_VARIABLE, now, random_uuid, seed_from_environment
from object_mother_pattern.mothers import DateMother, DatetimeMother, IntegerMother, StringMother
from object_mother_pattern.mothers.identifiers import (
    UlidMother,
    UuidV1Mother,
    UuidV4Mother,
    UuidV6Mother,
    UuidV7Mother,
    UuidV8Mother,
)


@fixture(autouse=True)
def _unseeded_mothers() -> Iterator[None]:
    yield
    BaseMother.seed(value=None)


def _values() -> tuple[Any, ...]:
    return (
        IntegerMother.create(),
        StringMother.create(),
        DateMother.create(),
        DatetimeMother.create(),
        UlidMother.create(),
        UuidV1Mother.create(),
        UuidV4Mother.create(),
        UuidV6Mother.create(),
        UuidV7Mother.create(),
        UuidV8Mother.create(),
        IntegerMother.invalid_type(),
    )


@mark.unit_testing
def test_base_mother_seed_method_same_seed_creates_same_values() -> None:
    BaseMother.seed(value=42)
    first = _values()

    BaseMother.seed(value=42)
    second = _values()

    assert first == second


@mark.unit_testing
def test_base_mother_seed_method_different_seeds_create_different_values() -> None:
    BaseMother.seed(value=1)
    first = _values()

    BaseMother.seed(value=2)
    second = _values()

    assert first != second


@mark.unit_testing
def test_base_mother_seed_method_ignores_global_random_calls() -> None:
    BaseMother.seed(value=42)
    first = _values()

    BaseMother.seed(value=42)
    random.seed(a=7)
    random.random()  # noqa: S311
    second = _values()

    assert first == second


@mark.unit_testing
def test_base_mother_seed_method_fixes_now_to_start_of_utc_day() -> None:
    BaseMother.seed(value=42)

    assert now() == datetime.now(tz=UTC).replace(hour=0, minute=0, second=0, microsecond=0)


@mark.unit_testing
def test_base_mother_seed_method_none_uses_real_now() -> None:
    BaseMother.seed(value=42)
    BaseMother.seed(value=None)

    assert abs(now() - datetime.now(tz=UTC)) < timedelta(minutes=1)


@mark.unit_testing
def test_base_mother_seed_method_invalid_value_type() -> None:
    value = 1.5

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'BaseMother value <<<{value}>>> must be an integer. Got <<<{type(value).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        BaseMother.seed(value=value)  # type: ignore[ty:invalid-argument-type]


@mark.unit_testing
def test_base_mother_seed_method_boolean_value() -> None:
    value = True

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'BaseMother value <<<{value}>>> must be an integer. Got <<<{type(value).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        BaseMother.seed(value=value)


@mark.unit_testing
def test_seed_from_environment_method_seeds_mothers(monkeypatch: MonkeyPatch) -> None:
    BaseMother.seed(value=42)
    expected = _values()

    monkeypatch.setenv(name=SEED_ENVIRONMENT_VARIABLE, value='42')
    seed_from_environment()

    assert _values() == expected


@mark.unit_testing
def test_seed_from_environment_method_without_variable(monkeypatch: MonkeyPatch) -> None:
    monkeypatch.delenv(name=SEED_ENVIRONMENT_VARIABLE, raising=False)
    seed_from_environment()

    assert abs(now() - datetime.now(tz=UTC)) < timedelta(minutes=1)


@mark.unit_testing
def test_seed_from_environment_method_invalid_variable(monkeypatch: MonkeyPatch) -> None:
    monkeypatch.setenv(name=SEED_ENVIRONMENT_VARIABLE, value='abc')

    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern='OBJECT_MOTHER_PATTERN_SEED <<<abc>>> must be an integer.'),
    ):
        seed_from_environment()


@mark.unit_testing
def test_random_uuid_method_sets_version_and_variant() -> None:
    uuid = random_uuid(version=4)

    assert uuid.version == 4
    assert uuid.variant == RFC_4122


@mark.unit_testing
def test_random_uuid_method_sets_version_8() -> None:
    uuid = random_uuid(version=8)

    assert uuid.version == 8
    assert uuid.variant == RFC_4122


def _uuid_time_to_datetime(*, time: int) -> datetime:
    return datetime(year=1582, month=10, day=15, tzinfo=UTC) + timedelta(microseconds=time // 10)


@mark.unit_testing
def test_time_uuid_method_version_1_uses_current_time() -> None:
    uuid = UuidV1Mother.create()

    assert abs(_uuid_time_to_datetime(time=uuid.time) - datetime.now(tz=UTC)) < timedelta(minutes=1)


@mark.unit_testing
def test_time_uuid_method_version_1_increases_in_creation_order() -> None:
    uuids = [UuidV1Mother.create() for _ in range(100)]

    assert all(first.time < second.time for first, second in pairwise(uuids))


@mark.unit_testing
def test_time_uuid_method_version_6_uses_current_time() -> None:
    uuid = UuidV6Mother.create()
    time = (uuid.int >> 96) << 28 | ((uuid.int >> 80) & 0xFFFF) << 12 | (uuid.int >> 64) & 0xFFF

    assert abs(_uuid_time_to_datetime(time=time) - datetime.now(tz=UTC)) < timedelta(minutes=1)


@mark.unit_testing
def test_time_uuid_method_version_6_sorts_in_creation_order() -> None:
    uuids = [UuidV6Mother.create() for _ in range(100)]

    assert uuids == sorted(set(uuids))


@mark.unit_testing
def test_time_uuid_method_version_7_uses_current_time() -> None:
    uuid = UuidV7Mother.create()

    assert abs(datetime.fromtimestamp((uuid.int >> 80) / 1000, tz=UTC) - datetime.now(tz=UTC)) < timedelta(minutes=1)


@mark.unit_testing
def test_time_uuid_method_version_7_sorts_in_creation_order() -> None:
    uuids = [UuidV7Mother.create() for _ in range(100)]

    assert uuids == sorted(set(uuids))


@mark.unit_testing
def test_time_uuid_method_seeded_version_7_sorts_in_creation_order() -> None:
    BaseMother.seed(value=42)
    uuids = [UuidV7Mother.create() for _ in range(100)]

    assert uuids == sorted(set(uuids))
