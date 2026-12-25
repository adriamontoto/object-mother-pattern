from datetime import timedelta
from re import escape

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
        match=escape(pattern='DurationMother min <<<0:00:00.000001>>> must be lower than or equal to max <<<0:00:00>>>.'),  # noqa: E501
    ):  # fmt: skip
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
        match=escape(pattern='DurationMother min <<<0:00:00>>> must be lower than or equal to max <<<-1 day, 23:59:59.999999>>>.'),  # noqa: E501
    ):  # fmt: skip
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
        match=escape(pattern='DurationMother min <<<0:00:00>>> must be lower than or equal to max <<<-1 day, 23:59:59.999999>>>.'),  # noqa: E501
    ):  # fmt: skip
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
        match=escape(pattern='DurationMother min <<<0:00:00.000001>>> must be lower than or equal to max <<<0:00:00>>>.'),  # noqa: E501
    ):  # fmt: skip
        DurationMother.negative_or_zero(min=timedelta.resolution)


@mark.unit_testing
def test_duration_mother_create_method_invalid_min_type() -> None:
    min_value = DurationMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'DurationMother min <<<{min_value}>>> must be a timedelta. Got <<<{type(min_value).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        DurationMother.create(min=min_value)


@mark.unit_testing
def test_duration_mother_create_method_invalid_max_type() -> None:
    max_value = DurationMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'DurationMother max <<<{max_value}>>> must be a timedelta. Got <<<{type(max_value).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        DurationMother.create(max=max_value)


@mark.unit_testing
def test_duration_mother_create_method_min_greater_than_max() -> None:
    min_value = timedelta(days=2)
    max_value = timedelta(days=1)

    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'DurationMother min <<<{min_value}>>> must be lower than or equal to max <<<{max_value}>>>.'),  # noqa: E501
    ):  # fmt: skip
        DurationMother.create(min=min_value, max=max_value)


@mark.unit_testing
def test_duration_mother_create_method_value() -> None:
    value = DurationMother.create()

    assert DurationMother.create(value=value) == value


@mark.unit_testing
def test_duration_mother_create_method_invalid_value_type() -> None:
    value = DurationMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'DurationMother value <<<{value}>>> must be a timedelta. Got <<<{type(value).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        DurationMother.create(value=value)
