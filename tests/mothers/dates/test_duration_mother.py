from datetime import timedelta

from pytest import mark, raises as assert_raises
from value_object_pattern.usables.dates import (
    DurationValueObject,
    NegativeDurationValueObject,
    NegativeOrZeroDurationValueObject,
    PositiveDurationValueObject,
    PositiveOrZeroDurationValueObject,
)

from object_mother_pattern.mothers.dates import DurationMother


@mark.unit_testing
def test_duration_mother_create_method_happy_path() -> None:
    value = DurationMother.create()

    assert type(value) is timedelta
    assert timedelta(days=-100) <= value <= timedelta(days=100)
    assert DurationValueObject(value=value).value == value


@mark.unit_testing
def test_duration_mother_create_method_min_equal_to_max() -> None:
    assert DurationMother.create(min=timedelta(hours=3), max=timedelta(hours=3)) == timedelta(hours=3)


@mark.unit_testing
def test_duration_mother_invalid_type_method() -> None:
    assert type(DurationMother.invalid_type()) is not timedelta


@mark.unit_testing
def test_duration_mother_positive_method() -> None:
    value = DurationMother.positive()

    assert PositiveDurationValueObject(value=value).value == value


@mark.unit_testing
def test_duration_mother_positive_method_boundary() -> None:
    assert DurationMother.positive(max=timedelta.resolution) == timedelta.resolution


@mark.unit_testing
def test_duration_mother_positive_method_invalid_max() -> None:
    with assert_raises(
        expected_exception=ValueError,
        match='DurationMother min value must be less than or equal to max value.',
    ):
        DurationMother.positive(max=timedelta(0))


@mark.unit_testing
def test_duration_mother_positive_or_zero_method() -> None:
    value = DurationMother.positive_or_zero()

    assert PositiveOrZeroDurationValueObject(value=value).value == value


@mark.unit_testing
def test_duration_mother_positive_or_zero_method_boundary() -> None:
    assert DurationMother.positive_or_zero(max=timedelta(0)) == timedelta(0)


@mark.unit_testing
def test_duration_mother_positive_or_zero_method_invalid_max() -> None:
    with assert_raises(
        expected_exception=ValueError,
        match='DurationMother min value must be less than or equal to max value.',
    ):
        DurationMother.positive_or_zero(max=-timedelta.resolution)


@mark.unit_testing
def test_duration_mother_negative_method() -> None:
    value = DurationMother.negative()

    assert NegativeDurationValueObject(value=value).value == value


@mark.unit_testing
def test_duration_mother_negative_method_boundary() -> None:
    assert DurationMother.negative(min=-timedelta.resolution) == -timedelta.resolution


@mark.unit_testing
def test_duration_mother_negative_method_invalid_min() -> None:
    with assert_raises(
        expected_exception=ValueError,
        match='DurationMother min value must be less than or equal to max value.',
    ):
        DurationMother.negative(min=timedelta(0))


@mark.unit_testing
def test_duration_mother_negative_or_zero_method() -> None:
    value = DurationMother.negative_or_zero()

    assert NegativeOrZeroDurationValueObject(value=value).value == value


@mark.unit_testing
def test_duration_mother_negative_or_zero_method_boundary() -> None:
    assert DurationMother.negative_or_zero(min=timedelta(0)) == timedelta(0)


@mark.unit_testing
def test_duration_mother_negative_or_zero_method_invalid_min() -> None:
    with assert_raises(
        expected_exception=ValueError,
        match='DurationMother min value must be less than or equal to max value.',
    ):
        DurationMother.negative_or_zero(min=timedelta.resolution)


@mark.unit_testing
def test_duration_mother_create_method_invalid_min_type() -> None:
    with assert_raises(
        expected_exception=TypeError,
        match='DurationMother min value must be a timedelta.',
    ):
        DurationMother.create(min=DurationMother.invalid_type())


@mark.unit_testing
def test_duration_mother_create_method_invalid_max_type() -> None:
    with assert_raises(
        expected_exception=TypeError,
        match='DurationMother max value must be a timedelta.',
    ):
        DurationMother.create(max=DurationMother.invalid_type())


@mark.unit_testing
def test_duration_mother_create_method_min_greater_than_max() -> None:
    with assert_raises(
        expected_exception=ValueError,
        match='DurationMother min value must be less than or equal to max value.',
    ):
        DurationMother.create(min=timedelta(days=2), max=timedelta(days=1))


@mark.unit_testing
def test_duration_mother_create_method_value() -> None:
    value = DurationMother.create()

    assert DurationMother.create(value=value) == value


@mark.unit_testing
def test_duration_mother_create_method_invalid_value_type() -> None:
    with assert_raises(
        expected_exception=TypeError,
        match='DurationMother value must be a timedelta.',
    ):
        DurationMother.create(value=DurationMother.invalid_type())
