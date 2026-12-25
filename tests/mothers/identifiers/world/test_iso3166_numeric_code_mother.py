from re import escape

from pytest import mark, raises as assert_raises
from value_object_pattern.usables.identifiers.world import Iso3166NumericCodeValueObject

from object_mother_pattern.mothers.identifiers.world import Iso3166NumericCodeMother
from object_mother_pattern.mothers.identifiers.world.utils import get_iso3166_numeric_codes


@mark.unit_testing
def test_iso3166_numeric_code_mother_create_method_happy_path() -> None:
    value = Iso3166NumericCodeMother.create()

    assert type(value) is int
    assert Iso3166NumericCodeValueObject(value=value).value == value


@mark.unit_testing
def test_iso3166_numeric_code_mother_create_method_value_in_iso3166_numeric_codes() -> None:
    value = Iso3166NumericCodeMother.create()

    assert value in get_iso3166_numeric_codes()


@mark.unit_testing
def test_iso3166_numeric_code_mother_create_method_format() -> None:
    value = Iso3166NumericCodeMother.create()

    assert 1 <= value <= 999


@mark.unit_testing
def test_iso3166_numeric_code_mother_create_method_value() -> None:
    value = Iso3166NumericCodeMother.create()

    assert Iso3166NumericCodeMother.create(value=value) == value


@mark.unit_testing
def test_iso3166_numeric_code_mother_create_method_invalid_value_type() -> None:
    value = Iso3166NumericCodeMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'Iso3166NumericCodeMother value <<<{value}>>> must be an integer. Got <<<{type(value).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        Iso3166NumericCodeMother.create(value=value)


@mark.unit_testing
def test_iso3166_numeric_code_mother_create_method_invalid_value_format() -> None:
    value = Iso3166NumericCodeMother.invalid_value()

    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'Iso3166NumericCodeMother value <<<{value}>>> must be a positive integer.'),
    ):
        Iso3166NumericCodeMother.create(value=value)


@mark.unit_testing
def test_iso3166_numeric_code_mother_invalid_type_method() -> None:
    assert type(Iso3166NumericCodeMother.invalid_type()) is not int


@mark.unit_testing
def test_iso3166_numeric_code_mother_invalid_value_method() -> None:
    value = Iso3166NumericCodeMother.invalid_value()

    assert type(value) is int
    assert value not in get_iso3166_numeric_codes()
