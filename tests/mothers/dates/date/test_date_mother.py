from datetime import UTC, date, datetime, timedelta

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
    with assert_raises(
        expected_exception=TypeError,
        match='DateMother value must be a date.',
    ):
        DateMother.create(value=DateMother.invalid_type())


@mark.unit_testing
def test_date_mother_create_method_invalid_start_date_type() -> None:
    with assert_raises(
        expected_exception=TypeError,
        match='DateMother start_date must be a date.',
    ):
        DateMother.create(start_date=DateMother.invalid_type())


@mark.unit_testing
def test_date_mother_create_method_invalid_end_date_type() -> None:
    with assert_raises(
        expected_exception=TypeError,
        match='DateMother end_date must be a date.',
    ):
        DateMother.create(end_date=DateMother.invalid_type())


@mark.unit_testing
def test_date_mother_create_method_start_date_greater_than_end_date() -> None:
    start_date = date(year=2025, month=1, day=1)
    end_date = date(year=2024, month=1, day=1)

    with assert_raises(
        expected_exception=ValueError,
        match='DateMother end_date must be older than start_date.',
    ):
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
    with assert_raises(
        expected_exception=TypeError,
        match='DateMother start_date must be a date.',
    ):
        DateMother.out_of_range(start_date=DateMother.invalid_type())


@mark.unit_testing
def test_date_mother_out_of_range_method_invalid_end_date_type() -> None:
    with assert_raises(
        expected_exception=TypeError,
        match='DateMother end_date must be a date.',
    ):
        DateMother.out_of_range(end_date=DateMother.invalid_type())


@mark.unit_testing
def test_date_mother_out_of_range_method_invalid_range_type() -> None:
    with assert_raises(
        expected_exception=TypeError,
        match='DateMother range must be an integer.',
    ):
        DateMother.out_of_range(range=IntegerMother.invalid_type())


@mark.unit_testing
def test_date_mother_out_of_range_method_invalid_range_value() -> None:
    with assert_raises(
        expected_exception=ValueError,
        match='DateMother range must be a positive integer.',
    ):
        DateMother.out_of_range(range=IntegerMother.negative())


@mark.unit_testing
def test_date_mother_out_of_range_method_start_date_greater_than_end_date() -> None:
    start_date = date(year=2025, month=1, day=1)
    end_date = date(year=2024, month=1, day=1)

    with assert_raises(
        expected_exception=ValueError,
        match='DateMother end_date must be older than start_date.',
    ):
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
