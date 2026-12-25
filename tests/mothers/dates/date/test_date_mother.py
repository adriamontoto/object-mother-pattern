from datetime import UTC, date, datetime, timedelta
from re import escape

from pytest import mark, raises as assert_raises

from object_mother_pattern.mothers import DateMother, IntegerMother


@mark.unit_testing
def test_date_mother_create_method_happy_path() -> None:
    value = DateMother.create()

    assert type(value) is date


@mark.unit_testing
def test_date_mother_create_method_value() -> None:
    value = DateMother.create()

    assert DateMother.create(value=value) == value


@mark.unit_testing
def test_date_mother_invalid_type_method() -> None:
    assert type(DateMother.invalid_type()) is not date


@mark.unit_testing
def test_date_mother_create_method_invalid_value_type() -> None:
    value = DateMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'DateMother value <<<{value}>>> must be a date. Got <<<{type(value).__name__}>>> type.'),
    ):
        DateMother.create(value=value)


@mark.unit_testing
def test_date_mother_create_method_invalid_start_date_type() -> None:
    start_date = DateMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'DateMother start_date <<<{start_date}>>> must be a date. Got <<<{type(start_date).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        DateMother.create(start_date=start_date)


@mark.unit_testing
def test_date_mother_create_method_invalid_end_date_type() -> None:
    end_date = DateMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'DateMother end_date <<<{end_date}>>> must be a date. Got <<<{type(end_date).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        DateMother.create(end_date=end_date)


@mark.unit_testing
def test_date_mother_create_method_start_date_greater_than_end_date() -> None:
    start_date = date(year=2025, month=1, day=1)
    end_date = date(year=2024, month=1, day=1)

    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'DateMother start_date <<<{start_date.isoformat()}>>> must be earlier than or equal to end_date <<<{end_date.isoformat()}>>>.'),  # noqa: E501
    ):  # fmt: skip
        DateMother.create(start_date=start_date, end_date=end_date)


@mark.unit_testing
def test_date_mother_out_of_range_method_happy_path() -> None:
    start_date = date(year=2000, month=1, day=1)
    end_date = date(year=2020, month=1, day=1)

    value = DateMother.out_of_range(start_date=start_date, end_date=end_date)

    assert type(value) is date
    assert value < start_date or value > end_date


@mark.unit_testing
def test_date_mother_out_of_range_method_invalid_start_date_type() -> None:
    start_date = DateMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'DateMother start_date <<<{start_date}>>> must be a date. Got <<<{type(start_date).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        DateMother.out_of_range(start_date=start_date)


@mark.unit_testing
def test_date_mother_out_of_range_method_invalid_end_date_type() -> None:
    end_date = DateMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'DateMother end_date <<<{end_date}>>> must be a date. Got <<<{type(end_date).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        DateMother.out_of_range(end_date=end_date)


@mark.unit_testing
def test_date_mother_out_of_range_method_invalid_range_type() -> None:
    range_value = IntegerMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'DateMother range <<<{range_value}>>> must be an integer. Got <<<{type(range_value).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        DateMother.out_of_range(range=range_value)


@mark.unit_testing
def test_date_mother_out_of_range_method_invalid_range_value() -> None:
    range_value = IntegerMother.negative()

    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'DateMother range <<<{range_value}>>> must be a positive or zero integer.'),
    ):
        DateMother.out_of_range(range=range_value)


@mark.unit_testing
def test_date_mother_out_of_range_method_start_date_greater_than_end_date() -> None:
    start_date = date(year=2025, month=1, day=1)
    end_date = date(year=2024, month=1, day=1)

    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'DateMother start_date <<<{start_date.isoformat()}>>> must be earlier than or equal to end_date <<<{end_date.isoformat()}>>>.'),  # noqa: E501
    ):  # fmt: skip
        DateMother.out_of_range(start_date=start_date, end_date=end_date)


@mark.unit_testing
def test_date_mother_create_method_start_date_equal_to_end_date() -> None:
    value = date(year=2000, month=2, day=29)

    assert DateMother.create(start_date=value, end_date=value) == value


@mark.unit_testing
def test_date_mother_create_method_default_range() -> None:
    today = datetime.now(tz=UTC).date()

    value = DateMother.create()

    assert date(year=today.year - 100, month=today.month, day=1) <= value <= today


@mark.unit_testing
def test_date_mother_out_of_range_method_default_range() -> None:
    today = datetime.now(tz=UTC).date()

    value = DateMother.out_of_range()

    hundred_years_ago = date(year=today.year - 100, month=today.month, day=1) + timedelta(days=today.day - 1)
    assert value < hundred_years_ago or value > today


@mark.unit_testing
def test_date_mother_out_of_range_method_range_offset() -> None:
    start_date = date(year=2000, month=1, day=1)
    end_date = date(year=2020, month=1, day=1)

    value = DateMother.out_of_range(start_date=start_date, end_date=end_date, range=1)

    assert date(year=1998, month=12, day=31) <= value < start_date or end_date < value <= date(
        year=2021, month=1, day=2
    )


@mark.unit_testing
def test_date_mother_out_of_range_method_zero_range() -> None:
    start_date = date(year=2000, month=1, day=1)
    end_date = date(year=2020, month=1, day=1)

    value = DateMother.out_of_range(start_date=start_date, end_date=end_date, range=0)

    assert value in (start_date - timedelta(days=1), end_date + timedelta(days=1))


@mark.unit_testing
def test_date_mother_out_of_range_method_leap_day_boundaries() -> None:
    leap_day = date(year=2000, month=2, day=29)

    value = DateMother.out_of_range(start_date=leap_day, end_date=leap_day, range=1)

    assert value != leap_day
    assert date(year=1999, month=2, day=27) <= value <= date(year=2001, month=3, day=1)


@mark.unit_testing
def test_date_mother_out_of_range_method_maximum_end_date() -> None:
    start_date = date(year=2000, month=1, day=1)

    assert DateMother.out_of_range(start_date=start_date, end_date=date.max) < start_date


@mark.unit_testing
def test_date_mother_out_of_range_method_minimum_start_date() -> None:
    end_date = date(year=2000, month=1, day=1)

    assert DateMother.out_of_range(start_date=date.min, end_date=end_date) > end_date


@mark.unit_testing
def test_date_mother_out_of_range_method_window_is_cut_at_calendar_limits() -> None:
    start_date = date(year=2, month=1, day=1)
    end_date = date(year=9998, month=1, day=1)

    for _ in range(50):
        value = DateMother.out_of_range(start_date=start_date, end_date=end_date)

        assert value < start_date or value > end_date


@mark.unit_testing
def test_date_mother_out_of_range_method_full_calendar_range() -> None:
    with assert_raises(
        expected_exception=ValueError,
        match='DateMother start_date <<<0001-01-01>>> and end_date <<<9999-12-31>>> must leave a supported date out of the range.',  # noqa: E501
    ):
        DateMother.out_of_range(start_date=date.min, end_date=date.max)
