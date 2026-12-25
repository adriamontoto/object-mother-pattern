from datetime import UTC, datetime
from re import escape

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
    value = StringDatetimeMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'StringDatetimeMother value <<<{value}>>> must be a string. Got <<<{type(value).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        StringDatetimeMother.create(value=value)


@mark.unit_testing
def test_string_datetime_mother_create_method_invalid_value_format() -> None:
    value = StringDatetimeMother.invalid_value()

    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'StringDatetimeMother value <<<{value}>>> is not a valid datetime.'),
    ):
        StringDatetimeMother.create(value=value)


@mark.unit_testing
def test_string_datetime_mother_create_method_invalid_start_datetime_type() -> None:
    start_datetime = DatetimeMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'DatetimeMother start_datetime <<<{start_datetime}>>> must be a datetime. Got <<<{type(start_datetime).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        StringDatetimeMother.create(start_datetime=start_datetime)


@mark.unit_testing
def test_string_datetime_mother_create_method_invalid_end_datetime_type() -> None:
    end_datetime = DatetimeMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'DatetimeMother end_datetime <<<{end_datetime}>>> must be a datetime. Got <<<{type(end_datetime).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        StringDatetimeMother.create(end_datetime=end_datetime)


@mark.unit_testing
def test_string_datetime_mother_create_method_start_datetime_greater_than_end_datetime() -> None:
    start_datetime = datetime(year=2025, month=1, day=1, tzinfo=UTC)
    end_datetime = datetime(year=2024, month=1, day=1, tzinfo=UTC)

    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'DatetimeMother start_datetime <<<{start_datetime.isoformat()}>>> must be earlier than or equal to end_datetime <<<{end_datetime.isoformat()}>>>.'),  # noqa: E501
    ):  # fmt: skip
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
    start_datetime = DatetimeMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'DatetimeMother start_datetime <<<{start_datetime}>>> must be a datetime. Got <<<{type(start_datetime).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        StringDatetimeMother.out_of_range(start_datetime=start_datetime)


@mark.unit_testing
def test_string_datetime_mother_out_of_range_method_invalid_end_datetime_type() -> None:
    end_datetime = DatetimeMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'DatetimeMother end_datetime <<<{end_datetime}>>> must be a datetime. Got <<<{type(end_datetime).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        StringDatetimeMother.out_of_range(end_datetime=end_datetime)


@mark.unit_testing
def test_string_datetime_mother_out_of_range_method_invalid_range_type() -> None:
    range_value = IntegerMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'DatetimeMother range <<<{range_value}>>> must be an integer. Got <<<{type(range_value).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        StringDatetimeMother.out_of_range(range=range_value)


@mark.unit_testing
def test_string_datetime_mother_out_of_range_method_invalid_range_value() -> None:
    range_value = IntegerMother.negative()

    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'DatetimeMother range <<<{range_value}>>> must be a positive or zero integer.'),
    ):
        StringDatetimeMother.out_of_range(range=range_value)


@mark.unit_testing
def test_string_datetime_mother_out_of_range_method_start_datetime_greater_than_end_datetime() -> None:
    start_datetime = datetime(year=2025, month=1, day=1, tzinfo=UTC)
    end_datetime = datetime(year=2024, month=1, day=1, tzinfo=UTC)

    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'DatetimeMother start_datetime <<<{start_datetime.isoformat()}>>> must be earlier than or equal to end_datetime <<<{end_datetime.isoformat()}>>>.'),  # noqa: E501
    ):  # fmt: skip
        StringDatetimeMother.out_of_range(start_datetime=start_datetime, end_datetime=end_datetime)


@mark.unit_testing
def test_string_datetime_mother_out_of_range_method_zero_range() -> None:
    start_datetime = datetime(year=2000, month=1, day=1, tzinfo=UTC)
    end_datetime = datetime(year=2020, month=1, day=1, tzinfo=UTC)

    value = StringDatetimeMother.out_of_range(start_datetime=start_datetime, end_datetime=end_datetime, range=0)

    parsed_datetime = datetime.fromisoformat(value)
    assert parsed_datetime < start_datetime or parsed_datetime > end_datetime
