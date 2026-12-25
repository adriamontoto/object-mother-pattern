from re import escape

from pytest import mark, raises as assert_raises
from value_object_pattern.usables.identifiers.world import CountryTldValueObject

from object_mother_pattern.mothers.identifiers.world import CountryTldMother
from object_mother_pattern.mothers.identifiers.world.utils import get_country_tlds


@mark.unit_testing
def test_country_tld_mother_create_method_happy_path() -> None:
    value = CountryTldMother.create()

    assert type(value) is str
    assert CountryTldValueObject(value=value).value == value.lstrip('.')


@mark.unit_testing
def test_country_tld_mother_create_method_value_in_country_tlds() -> None:
    value = CountryTldMother.create()

    assert value in get_country_tlds()


@mark.unit_testing
def test_country_tld_mother_create_method_format() -> None:
    value = CountryTldMother.create()

    assert value.startswith('.')
    assert len(value) == 3
    assert value == value.lower()


@mark.unit_testing
def test_country_tld_mother_create_method_value() -> None:
    value = CountryTldMother.create()

    assert CountryTldMother.create(value=value) == value


@mark.unit_testing
def test_country_tld_mother_create_method_invalid_value_type() -> None:
    value = CountryTldMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'CountryTldMother value <<<{value}>>> must be a string. Got <<<{type(value).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        CountryTldMother.create(value=value)


@mark.unit_testing
def test_country_tld_mother_create_method_invalid_value_format() -> None:
    value = CountryTldMother.invalid_value()

    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'CountryTldMother value <<<{value}>>> is not a valid country TLD.'),
    ):
        CountryTldMother.create(value=value)


@mark.unit_testing
def test_country_tld_mother_invalid_type_method() -> None:
    assert type(CountryTldMother.invalid_type()) is not str


@mark.unit_testing
def test_country_tld_mother_invalid_value_method() -> None:
    value = CountryTldMother.invalid_value()

    assert type(value) is str
    assert not value.isprintable()
