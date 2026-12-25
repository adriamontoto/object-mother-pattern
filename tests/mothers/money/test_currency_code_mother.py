from re import escape

from pytest import mark, raises as assert_raises
from value_object_pattern.usables.money import CurrencyCodeValueObject

from object_mother_pattern.mothers.money import CurrencyCodeMother
from object_mother_pattern.mothers.money.utils import get_iso4217_alpha3_codes


@mark.unit_testing
def test_currency_code_mother_create_method_happy_path() -> None:
    for _ in range(100):
        value = CurrencyCodeMother.create()

        assert type(value) is str
        assert CurrencyCodeValueObject(value=value).value == value


@mark.unit_testing
def test_get_iso4217_alpha3_codes_method_all_values_are_valid() -> None:
    codes = get_iso4217_alpha3_codes()

    assert len(codes) == len(set(codes)) > 0
    for code in codes:
        assert CurrencyCodeValueObject(value=code).value == code


@mark.unit_testing
def test_get_iso4217_alpha3_codes_method_is_cached() -> None:
    assert get_iso4217_alpha3_codes() is get_iso4217_alpha3_codes()


@mark.unit_testing
def test_currency_code_mother_create_method_value() -> None:
    value = CurrencyCodeMother.create()

    assert CurrencyCodeMother.create(value=value) == value


@mark.unit_testing
def test_currency_code_mother_create_method_invalid_value_type() -> None:
    value = CurrencyCodeMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'CurrencyCodeMother value <<<{value}>>> must be a string. Got <<<{type(value).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        CurrencyCodeMother.create(value=value)


@mark.unit_testing
def test_currency_code_mother_create_method_invalid_value_format() -> None:
    value = CurrencyCodeMother.invalid_value()

    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'CurrencyCodeMother value <<<{value}>>> is not a current ISO 4217 currency code.'),
    ):
        CurrencyCodeMother.create(value=value)


@mark.unit_testing
def test_currency_code_mother_invalid_type_method() -> None:
    assert type(CurrencyCodeMother.invalid_type()) is not str


@mark.unit_testing
def test_currency_code_mother_invalid_value_method() -> None:
    value = CurrencyCodeMother.invalid_value()

    assert type(value) is str
    assert not value.isprintable()
