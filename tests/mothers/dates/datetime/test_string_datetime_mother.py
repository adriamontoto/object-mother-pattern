from datetime import UTC, datetime

from pytest import mark, raises as assert_raises

from object_mother_pattern.mothers import DatetimeMother, IntegerMother, StringDatetimeMother


@mark.unit_testing
def test_string_datetime_mother_create_method_happy_path() -> None:
    value = StringDatetimeMother.create()

    assert type(value) is str
    datetime.fromisoformat(value)


@mark.unit_testing
def test_string_datetime_mother_create_method_value() -> None:
    value = StringDatetimeMother.create()

    assert StringDatetimeMother.create(value=value) == value


@mark.unit_testing
def test_string_datetime_mother_invalid_type_method() -> None:
    assert type(StringDatetimeMother.invalid_type()) is not str


@mark.unit_testing
def test_string_datetime_mother_invalid_value_method() -> None:
    value = StringDatetimeMother.invalid_value()

    assert type(value) is str
    assert not value.isprintable()


@mark.unit_testing
def test_string_datetime_mother_create_method_invalid_value_type() -> None:
    with assert_raises(
        expected_exception=TypeError,
        match='StringDatetimeMother value must be a string.',
    ):
        StringDatetimeMother.create(value=StringDatetimeMother.invalid_type())


@mark.unit_testing
def test_string_datetime_mother_create_method_invalid_start_datetime_type() -> None:
    with assert_raises(
        expected_exception=TypeError,
        match='DatetimeMother start_datetime must be a datetime.',
    ):
        StringDatetimeMother.create(start_datetime=DatetimeMother.invalid_type())


@mark.unit_testing
def test_string_datetime_mother_create_method_invalid_end_datetime_type() -> None:
    with assert_raises(
        expected_exception=TypeError,
        match='DatetimeMother end_datetime must be a datetime.',
    ):
        StringDatetimeMother.create(end_datetime=DatetimeMother.invalid_type())


@mark.unit_testing
def test_string_datetime_mother_create_method_start_datetime_greater_than_end_datetime() -> None:
    start_datetime = datetime(year=2025, month=1, day=1, tzinfo=UTC)
    end_datetime = datetime(year=2024, month=1, day=1, tzinfo=UTC)

    with assert_raises(
        expected_exception=ValueError,
        match='DatetimeMother end_datetime must be older than start_datetime.',
    ):
        StringDatetimeMother.create(start_datetime=start_datetime, end_datetime=end_datetime)


@mark.unit_testing
def test_string_datetime_mother_out_of_range_method_happy_path() -> None:
    start_datetime = datetime(year=2000, month=1, day=1, tzinfo=UTC)
    end_datetime = datetime(year=2020, month=1, day=1, tzinfo=UTC)

    value = StringDatetimeMother.out_of_range(start_datetime=start_datetime, end_datetime=end_datetime)

    assert type(value) is str
    parsed_datetime = datetime.fromisoformat(value)
    assert parsed_datetime < start_datetime or parsed_datetime > end_datetime


@mark.unit_testing
def test_string_datetime_mother_out_of_range_method_invalid_start_datetime_type() -> None:
    with assert_raises(
        expected_exception=TypeError,
        match='DatetimeMother start_datetime must be a datetime.',
    ):
        StringDatetimeMother.out_of_range(start_datetime=DatetimeMother.invalid_type())


@mark.unit_testing
def test_string_datetime_mother_out_of_range_method_invalid_end_datetime_type() -> None:
    with assert_raises(
        expected_exception=TypeError,
        match='DatetimeMother end_datetime must be a datetime.',
    ):
        StringDatetimeMother.out_of_range(end_datetime=DatetimeMother.invalid_type())


@mark.unit_testing
def test_string_datetime_mother_out_of_range_method_invalid_range_type() -> None:
    with assert_raises(
        expected_exception=TypeError,
        match='DatetimeMother range must be an integer.',
    ):
        StringDatetimeMother.out_of_range(range=IntegerMother.invalid_type())


@mark.unit_testing
def test_string_datetime_mother_out_of_range_method_invalid_range_value() -> None:
    with assert_raises(
        expected_exception=ValueError,
        match='DatetimeMother range must be a positive integer.',
    ):
        StringDatetimeMother.out_of_range(range=IntegerMother.negative())


@mark.unit_testing
def test_string_datetime_mother_out_of_range_method_start_datetime_greater_than_end_datetime() -> None:
    start_datetime = datetime(year=2025, month=1, day=1, tzinfo=UTC)
    end_datetime = datetime(year=2024, month=1, day=1, tzinfo=UTC)

    with assert_raises(
        expected_exception=ValueError,
        match='DatetimeMother end_datetime must be older than start_datetime.',
    ):
        StringDatetimeMother.out_of_range(start_datetime=start_datetime, end_datetime=end_datetime)


@mark.unit_testing
def test_string_datetime_mother_out_of_range_method_zero_range() -> None:
    start_datetime = datetime(year=2000, month=1, day=1, tzinfo=UTC)
    end_datetime = datetime(year=2020, month=1, day=1, tzinfo=UTC)

    value = StringDatetimeMother.out_of_range(start_datetime=start_datetime, end_datetime=end_datetime, range=0)

    parsed_datetime = datetime.fromisoformat(value)
    assert parsed_datetime < start_datetime or parsed_datetime > end_datetime
