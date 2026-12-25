from datetime import date

from pytest import mark, raises as assert_raises

from object_mother_pattern.mothers import DateMother, IntegerMother, StringDateMother


@mark.unit_testing
def test_string_date_mother_create_method_happy_path() -> None:
    value = StringDateMother.create()

    assert type(value) is str


@mark.unit_testing
def test_string_date_mother_create_method_value() -> None:
    value = StringDateMother.create()

    assert StringDateMother.create(value=value) == value


@mark.unit_testing
def test_string_date_mother_invalid_type_method() -> None:
    assert type(StringDateMother.invalid_type()) is not str


@mark.unit_testing
def test_string_date_mother_invalid_value_method() -> None:
    value = StringDateMother.invalid_value()

    assert type(value) is str
    assert not value.isprintable()


@mark.unit_testing
def test_string_date_mother_create_method_invalid_value_type() -> None:
    with assert_raises(
        expected_exception=TypeError,
        match='StringDateMother value must be a string.',
    ):
        StringDateMother.create(value=StringDateMother.invalid_type())


@mark.unit_testing
def test_string_date_mother_create_method_invalid_start_date_type() -> None:
    with assert_raises(
        expected_exception=TypeError,
        match='DateMother start_date must be a date.',
    ):
        StringDateMother.create(start_date=DateMother.invalid_type())


@mark.unit_testing
def test_string_date_mother_create_method_invalid_end_date_type() -> None:
    with assert_raises(
        expected_exception=TypeError,
        match='DateMother end_date must be a date.',
    ):
        StringDateMother.create(end_date=DateMother.invalid_type())


@mark.unit_testing
def test_string_date_mother_create_method_start_date_greater_than_end_date() -> None:
    start_date = date(year=2025, month=1, day=1)
    end_date = date(year=2024, month=1, day=1)

    with assert_raises(
        expected_exception=ValueError,
        match='DateMother end_date must be older than start_date.',
    ):
        StringDateMother.create(start_date=start_date, end_date=end_date)


@mark.unit_testing
def test_string_date_mother_out_of_range_method_happy_path() -> None:
    start_date = date(year=2000, month=1, day=1)
    end_date = date(year=2020, month=1, day=1)

    value = StringDateMother.out_of_range(start_date=start_date, end_date=end_date)

    assert type(value) is str
    parsed_date = date.fromisoformat(value)
    assert parsed_date < start_date or parsed_date > end_date


@mark.unit_testing
def test_string_date_mother_out_of_range_method_invalid_start_date_type() -> None:
    with assert_raises(
        expected_exception=TypeError,
        match='DateMother start_date must be a date.',
    ):
        StringDateMother.out_of_range(start_date=DateMother.invalid_type())


@mark.unit_testing
def test_string_date_mother_out_of_range_method_invalid_end_date_type() -> None:
    with assert_raises(
        expected_exception=TypeError,
        match='DateMother end_date must be a date.',
    ):
        StringDateMother.out_of_range(end_date=DateMother.invalid_type())


@mark.unit_testing
def test_string_date_mother_out_of_range_method_invalid_range_type() -> None:
    with assert_raises(
        expected_exception=TypeError,
        match='DateMother range must be an integer.',
    ):
        StringDateMother.out_of_range(range=IntegerMother.invalid_type())


@mark.unit_testing
def test_string_date_mother_out_of_range_method_invalid_range_value() -> None:
    with assert_raises(
        expected_exception=ValueError,
        match='DateMother range must be a positive integer.',
    ):
        StringDateMother.out_of_range(range=IntegerMother.negative())


@mark.unit_testing
def test_string_date_mother_out_of_range_method_start_date_greater_than_end_date() -> None:
    start_date = date(year=2025, month=1, day=1)
    end_date = date(year=2024, month=1, day=1)

    with assert_raises(
        expected_exception=ValueError,
        match='DateMother end_date must be older than start_date.',
    ):
        StringDateMother.out_of_range(start_date=start_date, end_date=end_date)


@mark.unit_testing
def test_string_date_mother_out_of_range_method_zero_range() -> None:
    start_date = date(year=2000, month=1, day=1)
    end_date = date(year=2020, month=1, day=1)

    value = StringDateMother.out_of_range(start_date=start_date, end_date=end_date, range=0)

    assert value in ('1999-12-31', '2020-01-02')
