from re import escape

from pytest import mark, raises as assert_raises
from value_object_pattern.usables.money import IbanValueObject

from object_mother_pattern.mothers import IbanMother


def _iban_is_valid(iban: str) -> bool:
    if len(iban) < 4:
        return False

    rearranged = f'{iban[4:]}{iban[:4]}'
    remainder = 0
    for char in rearranged:
        numeric = str(ord(char) - 55) if char.isalpha() else char
        for digit in numeric:
            remainder = (remainder * 10 + int(digit)) % 97

    return remainder == 1


@mark.unit_testing
def test_iban_mother_create_method_happy_path() -> None:
    value = IbanMother.create()

    assert type(value) is str
    assert value[:2].isalpha()
    assert value.isalnum()
    assert _iban_is_valid(value)


@mark.unit_testing
def test_iban_mother_create_method_with_country_code() -> None:
    value = IbanMother.create(country_code='DE')

    assert value.startswith('DE')
    assert len(value) == 22
    assert _iban_is_valid(value)


@mark.unit_testing
def test_iban_mother_create_method_spanish_iban_has_valid_control_digits() -> None:
    for _ in range(500):
        value = IbanMother.create(country_code='ES')

        assert len(value) == 24
        assert value[2:].isdigit()
        assert IbanValueObject(value=value).value == value


@mark.unit_testing
def test_iban_mother_spanish_control_digit_known_account() -> None:
    assert IbanMother._spanish_control_digit(digits='0021000418') == 4
    assert IbanMother._spanish_control_digit(digits='0200051332') == 5


@mark.unit_testing
def test_iban_mother_create_method_with_value() -> None:
    value = 'GB82WEST12345698765432'

    assert IbanMother.create(value=value) == value


@mark.unit_testing
def test_iban_mother_create_method_invalid_value_format() -> None:
    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern='IbanMother value is not a valid International Bank Account Number.'),
    ):
        IbanMother.create(value=IbanMother.invalid_value())


@mark.unit_testing
def test_iban_mother_create_method_invalid_country_code() -> None:
    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'IbanMother country_code <<<ZZ>>> must be one of <<<{sorted(IbanMother._COUNTRY_LENGTHS)}>>>.'),  # noqa: E501
    ):  # fmt: skip
        IbanMother.create(country_code='ZZ')


@mark.unit_testing
def test_iban_mother_invalid_type_method() -> None:
    value = IbanMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'IbanMother value <<<{value}>>> must be a string. Got <<<{type(value).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        IbanMother.create(value=value)


@mark.unit_testing
def test_iban_mother_create_method_invalid_country_code_type() -> None:
    country_code = IbanMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'IbanMother country_code <<<{country_code}>>> must be a string. Got <<<{type(country_code).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        IbanMother.create(country_code=country_code)


@mark.unit_testing
def test_iban_mother_invalid_value_method() -> None:
    invalid = IbanMother.invalid_value()
    assert type(invalid) is str
    if len(invalid) >= 4 and invalid[:2].isalpha():
        assert not _iban_is_valid(invalid)
