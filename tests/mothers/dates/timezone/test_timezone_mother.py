from datetime import tzinfo
from zoneinfo import ZoneInfo, available_timezones

from pytest import mark, raises as assert_raises

from object_mother_pattern.mothers.dates import StringTimezoneMother, TimezoneMother


@mark.unit_testing
def test_timezone_mother_create_method_happy_path() -> None:
    value = TimezoneMother.create()

    assert isinstance(value, tzinfo)
    assert str(value) in available_timezones()


@mark.unit_testing
def test_timezone_mother_create_method_value() -> None:
    value = ZoneInfo(StringTimezoneMother.create())

    assert TimezoneMother.create(value=value) == value


@mark.unit_testing
def test_timezone_mother_invalid_type_method() -> None:
    assert not isinstance(TimezoneMother.invalid_type(), tzinfo)


@mark.unit_testing
def test_timezone_mother_create_method_invalid_value_type() -> None:
    with assert_raises(
        expected_exception=TypeError,
        match='TimezoneMother value must be a tzinfo.',
    ):
        TimezoneMother.create(value=TimezoneMother.invalid_type())
