from re import escape

from pytest import mark, raises as assert_raises
from value_object_pattern.usables.identifiers.world import Iso3166Alpha3CodeValueObject

from object_mother_pattern.mothers.identifiers.world import Iso3166Alpha3CodeMother
from object_mother_pattern.mothers.identifiers.world.utils import get_iso3166_alpha3_codes


@mark.unit_testing
def test_iso3166_alpha3_code_mother_create_method_happy_path() -> None:
    value = Iso3166Alpha3CodeMother.create()

    assert type(value) is str
    assert Iso3166Alpha3CodeValueObject(value=value).value == value


@mark.unit_testing
def test_iso3166_alpha3_code_mother_create_method_value_in_iso3166_alpha3_codes() -> None:
    value = Iso3166Alpha3CodeMother.create()

    assert value in get_iso3166_alpha3_codes()


@mark.unit_testing
def test_iso3166_alpha3_code_mother_create_method_format() -> None:
    value = Iso3166Alpha3CodeMother.create()

    assert len(value) == 3
    assert value.isalpha()
    assert value == value.upper()


@mark.unit_testing
def test_iso3166_alpha3_code_mother_create_method_value() -> None:
    value = Iso3166Alpha3CodeMother.create()

    assert Iso3166Alpha3CodeMother.create(value=value) == value


@mark.unit_testing
def test_iso3166_alpha3_code_mother_create_method_invalid_value_type() -> None:
    value = Iso3166Alpha3CodeMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'Iso3166Alpha3CodeMother value <<<{value}>>> must be a string. Got <<<{type(value).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        Iso3166Alpha3CodeMother.create(value=value)


@mark.unit_testing
def test_iso3166_alpha3_code_mother_create_method_invalid_value_format() -> None:
    value = Iso3166Alpha3CodeMother.invalid_value()

    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'Iso3166Alpha3CodeMother value <<<{value}>>> is not a valid ISO 3166-1 alpha-3 country code.'),  # noqa: E501
    ):  # fmt: skip
        Iso3166Alpha3CodeMother.create(value=value)


@mark.unit_testing
def test_iso3166_alpha3_code_mother_invalid_type_method() -> None:
    assert type(Iso3166Alpha3CodeMother.invalid_type()) is not str


@mark.unit_testing
def test_iso3166_alpha3_code_mother_invalid_value_method() -> None:
    value = Iso3166Alpha3CodeMother.invalid_value()

    assert type(value) is str
    assert not value.isprintable()
