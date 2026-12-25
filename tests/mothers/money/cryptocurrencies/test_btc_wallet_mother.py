from re import escape

from pytest import mark, raises as assert_raises

from object_mother_pattern.mothers import IntegerMother, StringCase, StringMother
from object_mother_pattern.mothers.money.cryptocurrencies import BtcWalletMother


@mark.unit_testing
def test_btc_wallet_mother_create_method_happy_path() -> None:
    value = BtcWalletMother.create()

    assert type(value) is str
    assert len(value.split()) == 12


@mark.unit_testing
def test_btc_wallet_mother_create_method_value() -> None:
    value = BtcWalletMother.create()

    assert BtcWalletMother.create(value=value) == value


@mark.unit_testing
def test_btc_wallet_mother_create_method_random_word_number() -> None:
    word_number = IntegerMother.positive()
    value = BtcWalletMother.create(word_number=word_number)

    assert type(value) is str
    assert len(value.split()) == word_number


@mark.unit_testing
def test_btc_wallet_mother_create_method_invalid_value_type() -> None:
    value = BtcWalletMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'BtcWalletMother value <<<{value}>>> must be a string. Got <<<{type(value).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        BtcWalletMother.create(value=value)


@mark.unit_testing
def test_btc_wallet_mother_create_method_invalid_word_number_type() -> None:
    word_number = IntegerMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'BtcWalletMother word_number <<<{word_number}>>> must be an integer. Got <<<{type(word_number).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        BtcWalletMother.create(word_number=word_number)


@mark.unit_testing
def test_btc_wallet_mother_create_method_invalid_word_number_value() -> None:
    word_number = IntegerMother.create(min=-100, max=0)

    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'BtcWalletMother word_number <<<{word_number}>>> must be a positive integer.'),
    ):
        BtcWalletMother.create(word_number=word_number)


@mark.unit_testing
def test_btc_wallet_mother_invalid_type_method() -> None:
    assert type(BtcWalletMother.invalid_type()) is not str


@mark.unit_testing
def test_btc_wallet_mother_invalid_value_method() -> None:
    value = BtcWalletMother.invalid_value()

    assert type(value) is str
    assert not value.isprintable()


@mark.unit_testing
def test_btc_wallet_mother_create_method_lowercase_case() -> None:
    value = BtcWalletMother.create(string_case=StringCase.LOWERCASE)

    assert value.islower()


@mark.unit_testing
def test_btc_wallet_mother_create_method_uppercase_case() -> None:
    value = BtcWalletMother.create(string_case=StringCase.UPPERCASE)

    assert value.isupper()


@mark.unit_testing
def test_btc_wallet_mother_create_method_mixed_case() -> None:
    value = BtcWalletMother.create(string_case=StringCase.MIXEDCASE)

    assert all(char.islower() or char.isupper() or char.isspace() for char in value)


@mark.unit_testing
def test_btc_wallet_mother_create_method_invalid_case() -> None:
    string_case = StringMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'BtcWalletMother string_case <<<{string_case}>>> must be from the enumeration <<<StringCase>>>. Got <<<{type(string_case).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        BtcWalletMother.create(string_case=string_case)


@mark.unit_testing
def test_btc_wallet_mother_create_method_string_case_string_value() -> None:
    value = BtcWalletMother.create(string_case='uppercase')

    assert value == value.upper()
