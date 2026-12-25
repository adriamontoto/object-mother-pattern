from datetime import UTC, time
from re import escape

from pytest import mark, raises as assert_raises
from value_object_pattern.usables.dates import TimeValueObject

from object_mother_pattern.mothers.dates import TimeMother


@mark.unit_testing
def test_time_mother_create_method_happy_path() -> None:
    value = TimeMother.create()

    assert type(value) is time
    assert value.tzinfo is None
    assert TimeValueObject(value=value).value == value


@mark.unit_testing
def test_time_mother_create_method_range() -> None:
    start_time = time(hour=9, minute=30)
    end_time = time(hour=9, minute=31)

    for _ in range(100):
        assert start_time <= TimeMother.create(start_time=start_time, end_time=end_time) <= end_time


@mark.unit_testing
def test_time_mother_create_method_start_time_equal_to_end_time() -> None:
    assert TimeMother.create(start_time=time.max, end_time=time.max) == time.max


@mark.unit_testing
def test_time_mother_invalid_type_method() -> None:
    assert type(TimeMother.invalid_type()) is not time


@mark.unit_testing
def test_time_mother_create_method_invalid_start_time_type() -> None:
    start_time = TimeMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'TimeMother start_time <<<{start_time}>>> must be a time. Got <<<{type(start_time).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        TimeMother.create(start_time=start_time)


@mark.unit_testing
def test_time_mother_create_method_invalid_end_time_type() -> None:
    end_time = TimeMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'TimeMother end_time <<<{end_time}>>> must be a time. Got <<<{type(end_time).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        TimeMother.create(end_time=end_time)


@mark.unit_testing
def test_time_mother_create_method_start_time_with_timezone() -> None:
    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern='TimeMother start_time <<<01:00:00+00:00>>> and end_time <<<23:59:59.999999>>> must not have a timezone.'),  # noqa: E501
    ):  # fmt: skip
        TimeMother.create(start_time=time(hour=1, tzinfo=UTC))


@mark.unit_testing
def test_time_mother_create_method_end_time_with_timezone() -> None:
    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern='TimeMother start_time <<<00:00:00>>> and end_time <<<01:00:00+00:00>>> must not have a timezone.'),  # noqa: E501
    ):  # fmt: skip
        TimeMother.create(end_time=time(hour=1, tzinfo=UTC))


@mark.unit_testing
def test_time_mother_create_method_start_time_later_than_end_time() -> None:
    start_time = time(hour=2)
    end_time = time(hour=1)

    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'TimeMother start_time <<<{start_time.isoformat()}>>> must be earlier than or equal to end_time <<<{end_time.isoformat()}>>>.'),  # noqa: E501
    ):  # fmt: skip
        TimeMother.create(start_time=start_time, end_time=end_time)


@mark.unit_testing
def test_time_mother_create_method_value() -> None:
    value = TimeMother.create()

    assert TimeMother.create(value=value) == value


@mark.unit_testing
def test_time_mother_create_method_invalid_value_type() -> None:
    value = TimeMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'TimeMother value <<<{value}>>> must be a time. Got <<<{type(value).__name__}>>> type.'),
    ):
        TimeMother.create(value=value)
