from datetime import time
from re import escape

from pytest import mark, raises as assert_raises
from value_object_pattern.usables.dates import StringTimeValueObject

from object_mother_pattern.mothers.dates import StringTimeMother


@mark.unit_testing
def test_string_time_mother_create_method_happy_path() -> None:
    for _ in range(100):
        value = StringTimeMother.create()

        assert type(value) is str
        assert StringTimeValueObject(value=value).value == value


@mark.unit_testing
def test_string_time_mother_create_method_range() -> None:
    value = StringTimeMother.create(start_time=time(hour=9, minute=30), end_time=time(hour=9, minute=30))

    assert value == '09:30:00'


@mark.unit_testing
def test_string_time_mother_create_method_value() -> None:
    value = StringTimeMother.create()

    assert StringTimeMother.create(value=value) == value


@mark.unit_testing
def test_string_time_mother_create_method_invalid_value_type() -> None:
    value = StringTimeMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'StringTimeMother value <<<{value}>>> must be a string. Got <<<{type(value).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        StringTimeMother.create(value=value)


@mark.unit_testing
def test_string_time_mother_create_method_invalid_value_format() -> None:
    value = StringTimeMother.invalid_value()

    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'StringTimeMother value <<<{value}>>> is not a valid time.'),
    ):
        StringTimeMother.create(value=value)


@mark.unit_testing
def test_string_time_mother_invalid_type_method() -> None:
    assert type(StringTimeMother.invalid_type()) is not str


@mark.unit_testing
def test_string_time_mother_invalid_value_method() -> None:
    value = StringTimeMother.invalid_value()

    assert type(value) is str
    assert not value.isprintable()
