from datetime import UTC, date, datetime
from zoneinfo import ZoneInfo

from pytest import mark, raises as assert_raises

from object_mother_pattern.mothers.dates._calendar import shift_years


@mark.unit_testing
def test_shift_years_method_happy_path() -> None:
    assert shift_years(value=date(year=2020, month=6, day=15), years=3) == date(year=2023, month=6, day=15)


@mark.unit_testing
def test_shift_years_method_negative_years() -> None:
    assert shift_years(value=date(year=2020, month=6, day=15), years=-3) == date(year=2017, month=6, day=15)


@mark.unit_testing
def test_shift_years_method_zero_years() -> None:
    value = date(year=2020, month=2, day=29)

    assert shift_years(value=value, years=0) == value


@mark.unit_testing
def test_shift_years_method_clamps_leap_day() -> None:
    assert shift_years(value=date(year=2000, month=2, day=29), years=1) == date(year=2001, month=2, day=28)


@mark.unit_testing
def test_shift_years_method_clamps_leap_day_into_past() -> None:
    assert shift_years(value=date(year=2004, month=2, day=29), years=-1) == date(year=2003, month=2, day=28)


@mark.unit_testing
def test_shift_years_method_keeps_leap_day() -> None:
    assert shift_years(value=date(year=2000, month=2, day=29), years=4) == date(year=2004, month=2, day=29)


@mark.unit_testing
def test_shift_years_method_keeps_month_end() -> None:
    assert shift_years(value=date(year=2021, month=1, day=31), years=1) == date(year=2022, month=1, day=31)


@mark.unit_testing
def test_shift_years_method_handles_century_boundaries() -> None:
    assert shift_years(value=date(year=2000, month=2, day=29), years=-100) == date(year=1900, month=2, day=28)


@mark.unit_testing
def test_shift_years_method_returns_date_type() -> None:
    assert type(shift_years(value=date(year=2020, month=6, day=15), years=1)) is date


@mark.unit_testing
def test_shift_years_method_returns_datetime_type() -> None:
    assert type(shift_years(value=datetime(year=2020, month=6, day=15, tzinfo=UTC), years=1)) is datetime


@mark.unit_testing
def test_shift_years_method_preserves_datetime_fields() -> None:
    value = datetime(year=2000, month=2, day=29, hour=12, minute=30, second=15, microsecond=123456, tzinfo=UTC)

    assert shift_years(value=value, years=1) == datetime(
        year=2001,
        month=2,
        day=28,
        hour=12,
        minute=30,
        second=15,
        microsecond=123456,
        tzinfo=UTC,
    )


@mark.unit_testing
def test_shift_years_method_preserves_timezone() -> None:
    timezone = ZoneInfo(key='Europe/Madrid')

    result = shift_years(value=datetime(year=2020, month=7, day=1, hour=10, tzinfo=timezone), years=1)

    assert result.tzinfo is timezone


@mark.unit_testing
def test_shift_years_method_preserves_naive_datetime() -> None:
    result = shift_years(value=datetime.fromisoformat('2020-07-01T10:00:00'), years=1)

    assert result.tzinfo is None


@mark.unit_testing
def test_shift_years_method_resets_ambiguous_datetime_fold() -> None:
    value = datetime(year=2019, month=10, day=27, hour=2, minute=30, tzinfo=ZoneInfo(key='Europe/Berlin'), fold=1)

    result = shift_years(value=value, years=5)

    assert result == datetime(year=2024, month=10, day=27, hour=2, minute=30, tzinfo=ZoneInfo(key='Europe/Berlin'))
    assert result.fold == 0


@mark.unit_testing
def test_shift_years_method_year_after_maximum() -> None:
    with assert_raises(
        expected_exception=ValueError,
        match=r'(?:year 10000 is out of range|year must be in 1\.\.9999, not 10000)',
    ):
        shift_years(value=date.max, years=1)


@mark.unit_testing
def test_shift_years_method_year_before_minimum() -> None:
    with assert_raises(
        expected_exception=ValueError,
        match=r'(?:year 0 is out of range|year must be in 1\.\.9999, not 0)',
    ):
        shift_years(value=date.min, years=-1)
