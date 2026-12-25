from re import escape
from zoneinfo import available_timezones

from pytest import mark, raises as assert_raises

from object_mother_pattern.mothers.dates import StringTimezoneMother


@mark.unit_testing
def test_string_timezone_mother_create_method_happy_path() -> None:
    value = StringTimezoneMother.create()

    assert type(value) is str
    assert value in available_timezones()


@mark.unit_testing
def test_string_timezone_mother_create_method_value() -> None:
    value = StringTimezoneMother.create()

    assert StringTimezoneMother.create(value=value) == value


@mark.unit_testing
def test_string_timezone_mother_invalid_type_method() -> None:
    assert type(StringTimezoneMother.invalid_type()) is not str


@mark.unit_testing
def test_string_timezone_mother_create_method_invalid_value_type() -> None:
    value = StringTimezoneMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'StringTimezoneMother value <<<{value}>>> must be a string. Got <<<{type(value).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        StringTimezoneMother.create(value=value)


@mark.unit_testing
def test_string_timezone_mother_create_method_invalid_value_format() -> None:
    value = 'invalid'

    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'StringTimezoneMother value <<<{value}>>> must be a timezone.'),
    ):
        StringTimezoneMother.create(value=value)
