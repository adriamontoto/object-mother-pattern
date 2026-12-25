from re import escape

from pytest import mark, raises as assert_raises

from object_mother_pattern.mothers import (
    AmexCreditCardMother,
    CreditCardBrand,
    CreditCardMother,
    DiscoverCreditCardMother,
    MastercardCreditCardMother,
    VisaCreditCardMother,
)


def _luhn_is_valid(number: str) -> bool:
    digits = [int(char) for char in number if char.isdigit()]
    checksum = 0
    parity = len(digits) % 2
    for idx, digit in enumerate(digits):
        if idx % 2 == parity:
            digit *= 2
            if digit > 9:
                digit -= 9
        checksum += digit
    return checksum % 10 == 0


@mark.unit_testing
def test_amex_credit_card_mother_create_method_happy_path() -> None:
    value = AmexCreditCardMother.create()

    assert len(value) == 15
    assert value.startswith(('34', '37'))
    assert value.isdigit()
    assert _luhn_is_valid(value)


@mark.unit_testing
def test_discover_credit_card_mother_create_method_happy_path() -> None:
    value = DiscoverCreditCardMother.create()

    assert len(value) == 16
    assert value.startswith(('6011', '65', '64'))
    assert value.isdigit()
    assert _luhn_is_valid(value)


@mark.unit_testing
def test_mastercard_credit_card_mother_create_method_happy_path() -> None:
    value = MastercardCreditCardMother.create()

    assert len(value) == 16
    assert value[:2].isdigit()
    assert value.isdigit()
    assert _luhn_is_valid(value)


@mark.unit_testing
def test_visa_credit_card_mother_create_method_happy_path() -> None:
    value = VisaCreditCardMother.create()

    assert len(value) in (13, 16)
    assert value.startswith('4')
    assert value.isdigit()
    assert _luhn_is_valid(value)


@mark.unit_testing
def test_credit_card_mother_create_method_random_network() -> None:
    for _ in range(5):
        value = CreditCardMother.create()
        assert len(value) in (13, 15, 16)
        assert value.isdigit()
        assert _luhn_is_valid(value)


@mark.unit_testing
def test_credit_card_mother_create_method_visa_brand() -> None:
    value = CreditCardMother.create(brand=CreditCardBrand.VISA)

    assert value.startswith('4')


@mark.unit_testing
def test_credit_card_mother_create_method_amex_string_brand() -> None:
    value = CreditCardMother.create(brand='amex')

    assert value.startswith(('34', '37'))
    assert len(value) == 15


@mark.unit_testing
def test_credit_card_mother_create_method_mastercard_brand() -> None:
    value = CreditCardMother.create(brand=CreditCardBrand.MASTERCARD)

    assert len(value) == 16
    assert _luhn_is_valid(value)


@mark.unit_testing
def test_credit_card_mother_create_method_discover_brand() -> None:
    value = CreditCardMother.create(brand=CreditCardBrand.DISCOVER)

    assert value.startswith(('6011', '65', '64'))


@mark.unit_testing
def test_credit_card_mother_mother_for_brand_method_no_match() -> None:
    with assert_raises(
        expected_exception=AssertionError,
        match="Expected code to be unreachable, but got: 'unknown'",
    ):
        CreditCardMother._mother_for_brand(brand='unknown')  # type: ignore[ty:invalid-argument-type]


@mark.unit_testing
def test_credit_card_mother_create_method_exclude_all_brands() -> None:
    with assert_raises(
        expected_exception=ValueError,
        match='CreditCardMother exclude must not contain all the values of <<<CreditCardBrand>>>.',
    ):
        CreditCardMother.create(exclude=tuple(CreditCardBrand))


@mark.unit_testing
def test_credit_card_mother_create_method_exclude_specific_brand() -> None:
    with assert_raises(
        expected_exception=ValueError,
        match='CreditCardMother brand <<<visa>>> must not be excluded.',
    ):
        CreditCardMother.create(brand=CreditCardBrand.VISA, exclude=(CreditCardBrand.VISA,))


@mark.unit_testing
def test_credit_card_mother_create_method_invalid_brand_type() -> None:
    brand = CreditCardMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'CreditCardMother brand <<<{brand}>>> must be a CreditCardBrand or string. Got <<<{type(brand).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        CreditCardMother.create(brand=brand)


@mark.unit_testing
def test_credit_card_mother_create_method_invalid_brand_value() -> None:
    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'CreditCardMother brand <<<unknown>>> must be one of <<<{[brand.value for brand in CreditCardBrand]}>>>.'),  # noqa: E501
    ):  # fmt: skip
        CreditCardMother.create(brand='unknown')


@mark.unit_testing
def test_credit_card_mother_create_method_value() -> None:
    raw = '4111111111111111'
    assert CreditCardMother.create(value=raw) == raw


@mark.unit_testing
def test_credit_card_mother_create_method_invalid_value_type() -> None:
    value = CreditCardMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'CreditCardMother value <<<{value}>>> must be a string. Got <<<{type(value).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        CreditCardMother.create(value=value)


@mark.unit_testing
def test_credit_card_mother_invalid_value_method() -> None:
    invalid = CreditCardMother.invalid_value()
    assert type(invalid) is str
    if invalid.isdigit():
        assert not _luhn_is_valid(invalid)


@mark.unit_testing
def test_amex_credit_card_mother_create_method_value() -> None:
    assert AmexCreditCardMother.create(value='371449635398431') == '371449635398431'


@mark.unit_testing
def test_discover_credit_card_mother_create_method_value() -> None:
    assert DiscoverCreditCardMother.create(value='6011111111111117') == '6011111111111117'


@mark.unit_testing
def test_mastercard_credit_card_mother_create_method_value() -> None:
    assert MastercardCreditCardMother.create(value='5555555555554444') == '5555555555554444'


@mark.unit_testing
def test_visa_credit_card_mother_create_method_value() -> None:
    assert VisaCreditCardMother.create(value='4111111111111111') == '4111111111111111'


@mark.unit_testing
def test_amex_credit_card_mother_create_method_invalid_value_type() -> None:
    value = AmexCreditCardMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'AmexCreditCardMother value <<<{value}>>> must be a string. Got <<<{type(value).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        AmexCreditCardMother.create(value=value)


@mark.unit_testing
def test_amex_credit_card_mother_create_method_invalid_value_format() -> None:
    value = AmexCreditCardMother.invalid_value()

    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'AmexCreditCardMother value <<<{value}>>> is not a valid American Express credit card number.'),  # noqa: E501
    ):  # fmt: skip
        AmexCreditCardMother.create(value=value)


@mark.unit_testing
def test_discover_credit_card_mother_create_method_invalid_value_type() -> None:
    value = DiscoverCreditCardMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'DiscoverCreditCardMother value <<<{value}>>> must be a string. Got <<<{type(value).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        DiscoverCreditCardMother.create(value=value)


@mark.unit_testing
def test_mastercard_credit_card_mother_create_method_invalid_value_type() -> None:
    value = MastercardCreditCardMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'MastercardCreditCardMother value <<<{value}>>> must be a string. Got <<<{type(value).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        MastercardCreditCardMother.create(value=value)


@mark.unit_testing
def test_mastercard_credit_card_mother_create_method_invalid_value_format() -> None:
    value = MastercardCreditCardMother.invalid_value()

    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'MastercardCreditCardMother value <<<{value}>>> is not a valid Mastercard credit card number.'),  # noqa: E501
    ):  # fmt: skip
        MastercardCreditCardMother.create(value=value)


@mark.unit_testing
def test_visa_credit_card_mother_create_method_invalid_value_type() -> None:
    value = VisaCreditCardMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'VisaCreditCardMother value <<<{value}>>> must be a string. Got <<<{type(value).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        VisaCreditCardMother.create(value=value)


@mark.unit_testing
def test_visa_credit_card_mother_create_method_invalid_value_format() -> None:
    value = VisaCreditCardMother.invalid_value()

    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'VisaCreditCardMother value <<<{value}>>> is not a valid Visa credit card number.'),
    ):
        VisaCreditCardMother.create(value=value)


@mark.unit_testing
def test_amex_credit_card_mother_invalid_value_method() -> None:
    assert type(AmexCreditCardMother.invalid_value()) is str


@mark.unit_testing
def test_discover_credit_card_mother_invalid_value_method() -> None:
    assert type(DiscoverCreditCardMother.invalid_value()) is str


@mark.unit_testing
def test_mastercard_credit_card_mother_invalid_value_method() -> None:
    assert type(MastercardCreditCardMother.invalid_value()) is str


@mark.unit_testing
def test_visa_credit_card_mother_invalid_value_method() -> None:
    assert type(VisaCreditCardMother.invalid_value()) is str
