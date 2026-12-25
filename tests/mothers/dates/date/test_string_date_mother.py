from datetime import date
from re import escape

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
    value = StringDateMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'StringDateMother value <<<{value}>>> must be a string. Got <<<{type(value).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        StringDateMother.create(value=value)


@mark.unit_testing
def test_string_date_mother_create_method_invalid_value_format() -> None:
    value = StringDateMother.invalid_value()

    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'StringDateMother value <<<{value}>>> is not a valid date.'),
    ):
        StringDateMother.create(value=value)


@mark.unit_testing
def test_string_date_mother_create_method_invalid_start_date_type() -> None:
    start_date = DateMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'DateMother start_date <<<{start_date}>>> must be a date. Got <<<{type(start_date).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        StringDateMother.create(start_date=start_date)


@mark.unit_testing
def test_string_date_mother_create_method_invalid_end_date_type() -> None:
    end_date = DateMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'DateMother end_date <<<{end_date}>>> must be a date. Got <<<{type(end_date).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        StringDateMother.create(end_date=end_date)


@mark.unit_testing
def test_string_date_mother_create_method_start_date_greater_than_end_date() -> None:
    start_date = date(year=2025, month=1, day=1)
    end_date = date(year=2024, month=1, day=1)

    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'DateMother start_date <<<{start_date.isoformat()}>>> must be earlier than or equal to end_date <<<{end_date.isoformat()}>>>.'),  # noqa: E501
    ):  # fmt: skip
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
    start_date = DateMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'DateMother start_date <<<{start_date}>>> must be a date. Got <<<{type(start_date).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        StringDateMother.out_of_range(start_date=start_date)


@mark.unit_testing
def test_string_date_mother_out_of_range_method_invalid_end_date_type() -> None:
    end_date = DateMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'DateMother end_date <<<{end_date}>>> must be a date. Got <<<{type(end_date).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        StringDateMother.out_of_range(end_date=end_date)


@mark.unit_testing
def test_string_date_mother_out_of_range_method_invalid_range_type() -> None:
    range_value = IntegerMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'DateMother range <<<{range_value}>>> must be an integer. Got <<<{type(range_value).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        StringDateMother.out_of_range(range=range_value)


@mark.unit_testing
def test_string_date_mother_out_of_range_method_invalid_range_value() -> None:
    range_value = IntegerMother.negative()

    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'DateMother range <<<{range_value}>>> must be a positive or zero integer.'),
    ):
        StringDateMother.out_of_range(range=range_value)


@mark.unit_testing
def test_string_date_mother_out_of_range_method_start_date_greater_than_end_date() -> None:
    start_date = date(year=2025, month=1, day=1)
    end_date = date(year=2024, month=1, day=1)

    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'DateMother start_date <<<{start_date.isoformat()}>>> must be earlier than or equal to end_date <<<{end_date.isoformat()}>>>.'),  # noqa: E501
    ):  # fmt: skip
        StringDateMother.out_of_range(start_date=start_date, end_date=end_date)


@mark.unit_testing
def test_string_date_mother_out_of_range_method_zero_range() -> None:
    start_date = date(year=2000, month=1, day=1)
    end_date = date(year=2020, month=1, day=1)

    value = StringDateMother.out_of_range(start_date=start_date, end_date=end_date, range=0)

    assert value in ('1999-12-31', '2020-01-02')
