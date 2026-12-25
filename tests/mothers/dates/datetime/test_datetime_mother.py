from datetime import UTC, datetime, timedelta
from zoneinfo import ZoneInfo

from pytest import mark, raises as assert_raises

from object_mother_pattern.mothers import DatetimeMother, IntegerMother


@mark.unit_testing
def test_datetime_mother_create_method_happy_path() -> None:
    value = DatetimeMother.create()

    assert type(value) is datetime


@mark.unit_testing
def test_datetime_mother_create_method_value() -> None:
    value = DatetimeMother.create()

    assert DatetimeMother.create(value=value) == value


@mark.unit_testing
def test_datetime_mother_invalid_type_method() -> None:
    assert type(DatetimeMother.invalid_type()) is not datetime


@mark.unit_testing
def test_datetime_mother_create_method_invalid_value_type() -> None:
    with assert_raises(
        expected_exception=TypeError,
        match='DatetimeMother value must be a datetime.',
    ):
        DatetimeMother.create(value=DatetimeMother.invalid_type())


@mark.unit_testing
def test_datetime_mother_create_method_invalid_start_datetime_type() -> None:
    with assert_raises(
        expected_exception=TypeError,
        match='DatetimeMother start_datetime must be a datetime.',
    ):
        DatetimeMother.create(start_datetime=DatetimeMother.invalid_type())


@mark.unit_testing
def test_datetime_mother_create_method_invalid_end_datetime_type() -> None:
    with assert_raises(
        expected_exception=TypeError,
        match='DatetimeMother end_datetime must be a datetime.',
    ):
        DatetimeMother.create(end_datetime=DatetimeMother.invalid_type())


@mark.unit_testing
def test_datetime_mother_create_method_start_datetime_greater_than_end_datetime() -> None:
    start_datetime = datetime(year=2025, month=1, day=1, tzinfo=UTC)
    end_datetime = datetime(year=2024, month=1, day=1, tzinfo=UTC)

    with assert_raises(
        expected_exception=ValueError,
        match='DatetimeMother end_datetime must be older than start_datetime.',
    ):
        DatetimeMother.create(start_datetime=start_datetime, end_datetime=end_datetime)


@mark.unit_testing
def test_datetime_mother_out_of_range_method_happy_path() -> None:
    start_datetime = datetime(year=2000, month=1, day=1, tzinfo=UTC)
    end_datetime = datetime(year=2020, month=1, day=1, tzinfo=UTC)

    value = DatetimeMother.out_of_range(start_datetime=start_datetime, end_datetime=end_datetime)

    assert type(value) is datetime
    assert value < start_datetime or value > end_datetime


@mark.unit_testing
def test_datetime_mother_out_of_range_method_invalid_start_datetime_type() -> None:
    with assert_raises(
        expected_exception=TypeError,
        match='DatetimeMother start_datetime must be a datetime.',
    ):
        DatetimeMother.out_of_range(start_datetime=DatetimeMother.invalid_type())


@mark.unit_testing
def test_datetime_mother_out_of_range_method_invalid_end_datetime_type() -> None:
    with assert_raises(
        expected_exception=TypeError,
        match='DatetimeMother end_datetime must be a datetime.',
    ):
        DatetimeMother.out_of_range(end_datetime=DatetimeMother.invalid_type())


@mark.unit_testing
def test_datetime_mother_out_of_range_method_invalid_range_type() -> None:
    with assert_raises(
        expected_exception=TypeError,
        match='DatetimeMother range must be an integer.',
    ):
        DatetimeMother.out_of_range(range=IntegerMother.invalid_type())


@mark.unit_testing
def test_datetime_mother_out_of_range_method_invalid_range_value() -> None:
    with assert_raises(
        expected_exception=ValueError,
        match='DatetimeMother range must be a positive integer.',
    ):
        DatetimeMother.out_of_range(range=IntegerMother.negative())


@mark.unit_testing
def test_datetime_mother_out_of_range_method_start_datetime_greater_than_end_datetime() -> None:
    start_datetime = datetime(year=2025, month=1, day=1, tzinfo=UTC)
    end_datetime = datetime(year=2024, month=1, day=1, tzinfo=UTC)

    with assert_raises(
        expected_exception=ValueError,
        match='DatetimeMother end_datetime must be older than start_datetime.',
    ):
        DatetimeMother.out_of_range(start_datetime=start_datetime, end_datetime=end_datetime)


@mark.unit_testing
def test_datetime_mother_create_method_returns_utc_datetime() -> None:
    value = DatetimeMother.create()

    assert value.tzinfo is UTC


@mark.unit_testing
def test_datetime_mother_create_method_naive_datetimes() -> None:
    start_datetime = datetime.fromisoformat('2000-01-01T00:00:00')
    end_datetime = datetime.fromisoformat('2000-01-02T00:00:00')

    value = DatetimeMother.create(start_datetime=start_datetime, end_datetime=end_datetime)

    assert value.tzinfo is UTC
    assert start_datetime.replace(tzinfo=UTC) <= value <= end_datetime.replace(tzinfo=UTC) + timedelta(seconds=1)


@mark.unit_testing
def test_datetime_mother_create_method_naive_start_datetime_greater_than_end_datetime() -> None:
    start_datetime = datetime.fromisoformat('2025-01-01T00:00:00')
    end_datetime = datetime.fromisoformat('2024-01-01T00:00:00')

    with assert_raises(
        expected_exception=ValueError,
        match='DatetimeMother end_datetime must be older than start_datetime.',
    ):
        DatetimeMother.create(start_datetime=start_datetime, end_datetime=end_datetime)


@mark.unit_testing
def test_datetime_mother_create_method_non_utc_timezone_datetimes() -> None:
    start_datetime = datetime(year=2000, month=1, day=1, tzinfo=ZoneInfo(key='Europe/Madrid'))
    end_datetime = datetime(year=2000, month=1, day=2, tzinfo=ZoneInfo(key='Europe/Madrid'))

    value = DatetimeMother.create(start_datetime=start_datetime, end_datetime=end_datetime)

    assert value.tzinfo is UTC
    assert start_datetime <= value <= end_datetime + timedelta(seconds=1)


@mark.unit_testing
def test_datetime_mother_out_of_range_method_default_range() -> None:
    now = datetime.now(tz=UTC)

    value = DatetimeMother.out_of_range()

    hundred_years_ago = datetime(year=now.year - 100, month=now.month, day=1, tzinfo=UTC) + timedelta(days=now.day)
    assert value < hundred_years_ago or value > now


@mark.unit_testing
def test_datetime_mother_out_of_range_method_naive_datetimes() -> None:
    start_datetime = datetime.fromisoformat('2000-01-01T00:00:00')
    end_datetime = datetime.fromisoformat('2020-01-01T00:00:00')

    value = DatetimeMother.out_of_range(start_datetime=start_datetime, end_datetime=end_datetime)

    assert value.tzinfo is UTC
    assert value < start_datetime.replace(tzinfo=UTC) or value > end_datetime.replace(tzinfo=UTC)


@mark.unit_testing
def test_datetime_mother_out_of_range_method_zero_range() -> None:
    start_datetime = datetime(year=2000, month=1, day=1, tzinfo=UTC)
    end_datetime = datetime(year=2020, month=1, day=1, tzinfo=UTC)

    value = DatetimeMother.out_of_range(start_datetime=start_datetime, end_datetime=end_datetime, range=0)

    assert value < start_datetime or value > end_datetime


@mark.unit_testing
def test_datetime_mother_out_of_range_method_leap_day_boundaries() -> None:
    leap_day = datetime(year=2000, month=2, day=29, hour=12, tzinfo=UTC)

    value = DatetimeMother.out_of_range(start_datetime=leap_day, end_datetime=leap_day, range=1)

    assert value < leap_day - timedelta(hours=23) or value > leap_day + timedelta(hours=23)
    assert datetime(year=1999, month=2, day=27, hour=12, tzinfo=UTC) <= value
    assert value <= datetime(year=2001, month=3, day=1, hour=12, second=1, tzinfo=UTC)
