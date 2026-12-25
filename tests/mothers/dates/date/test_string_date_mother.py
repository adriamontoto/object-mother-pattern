from datetime import UTC, datetime

from dateutil.relativedelta import relativedelta
from pytest import mark, raises as assert_raises

from object_mother_pattern.mothers import DateMother, IntegerMother, StringDateMother


@mark.unit_testing
def test_string_date_mother_happy_path() -> None:
    value = StringDateMother.create()

    assert type(value) is str


@mark.unit_testing
def test_string_date_mother_value() -> None:
    value = StringDateMother.create()

    assert StringDateMother.create(value=value) == value


@mark.unit_testing
def test_string_date_mother_invalid_type() -> None:
    assert type(StringDateMother.invalid_type()) is not str


@mark.unit_testing
def test_string_date_mother_invalid_value() -> None:
    value = StringDateMother.invalid_value()

    assert type(value) is str
    assert not value.isprintable()


@mark.unit_testing
def test_string_date_mother_invalid_value_type() -> None:
    with assert_raises(
        expected_exception=TypeError,
        match='StringDateMother value must be a string.',
    ):
        StringDateMother.create(value=StringDateMother.invalid_type())


@mark.unit_testing
def test_string_date_mother_invalid_start_date_type() -> None:
    with assert_raises(
        expected_exception=TypeError,
        match='DateMother start_date must be a date.',
    ):
        StringDateMother.create(start_date=DateMother.invalid_type())


@mark.unit_testing
def test_string_date_mother_invalid_end_date_type() -> None:
    with assert_raises(
        expected_exception=TypeError,
        match='DateMother end_date must be a date.',
    ):
        StringDateMother.create(end_date=DateMother.invalid_type())


@mark.unit_testing
def test_string_date_mother_start_date_greater_than_end_date() -> None:
    start_date = DateMother.create(
        start_date=datetime.now(tz=UTC).date(),
        end_date=datetime.now(tz=UTC).date() + relativedelta(years=100),
    )
    end_date = DateMother.create(
        start_date=datetime.now(tz=UTC).date() - relativedelta(years=100),
        end_date=datetime.now(tz=UTC).date(),
    )

    with assert_raises(
        expected_exception=ValueError,
        match='DateMother end_date must be older than start_date.',
    ):
        StringDateMother.create(start_date=start_date, end_date=end_date)


@mark.unit_testing
def test_string_date_mother_out_of_range_method_happy_path() -> None:
    start_date = datetime.now(tz=UTC).date() - relativedelta(years=100)
    end_date = datetime.now(tz=UTC).date()

    value = StringDateMother.out_of_range(start_date=start_date, end_date=end_date)

    assert type(value) is str
    assert (
        start_date >= datetime.fromisoformat(value).date() <= end_date
        or start_date <= datetime.fromisoformat(value).date() >= end_date
    )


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
    start_date = DateMother.create(
        start_date=datetime.now(tz=UTC).date(),
        end_date=datetime.now(tz=UTC).date() + relativedelta(years=100),
    )
    end_date = DateMother.create(
        start_date=datetime.now(tz=UTC).date() - relativedelta(years=100),
        end_date=datetime.now(tz=UTC).date(),
    )

    with assert_raises(
        expected_exception=ValueError,
        match='DateMother end_date must be older than start_date.',
    ):
        StringDateMother.out_of_range(start_date=start_date, end_date=end_date)
