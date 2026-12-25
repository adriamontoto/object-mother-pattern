from re import escape

from pytest import mark, raises as assert_raises
from value_object_pattern.usables.identifiers.world.europe.spain import NifValueObject

from object_mother_pattern.mothers import StringCase, StringMother
from object_mother_pattern.mothers.identifiers.countries.spain import NifMother


@mark.unit_testing
def test_nif_mother_create_method_happy_path() -> None:
    value = NifMother.create()

    assert type(value) is str
    assert NifValueObject(value=value).value


@mark.unit_testing
def test_nif_mother_create_method_value() -> None:
    value = NifMother.create()

    assert NifMother.create(value=value) == value


@mark.unit_testing
def test_nif_mother_create_method_invalid_value_type() -> None:
    value = NifMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'NifMother value <<<{value}>>> must be a string. Got <<<{type(value).__name__}>>> type.'),
    ):
        NifMother.create(value=value)


@mark.unit_testing
def test_nif_mother_create_method_invalid_value_format() -> None:
    value = NifMother.invalid_value()

    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'NifMother value <<<{value}>>> is not a valid Spanish company NIF.'),
    ):
        NifMother.create(value=value)


@mark.unit_testing
def test_nif_mother_create_method_lowercase_case() -> None:
    value = NifMother.create(string_case=StringCase.LOWERCASE)

    assert NifValueObject(value=value).value
    assert value == value.lower()


@mark.unit_testing
def test_nif_mother_create_method_uppercase_case() -> None:
    value = NifMother.create(string_case=StringCase.UPPERCASE)

    assert NifValueObject(value=value).value
    assert value == value.upper()


@mark.unit_testing
def test_nif_mother_create_method_mixed_case() -> None:
    value = NifMother.create(string_case=StringCase.MIXEDCASE)

    assert NifValueObject(value=value).value
    assert value.isalnum()


@mark.unit_testing
def test_nif_mother_create_method_invalid_case() -> None:
    string_case = StringMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'NifMother string_case <<<{string_case}>>> must be from the enumeration <<<StringCase>>>. Got <<<{type(string_case).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        NifMother.create(string_case=string_case)


@mark.unit_testing
def test_nif_mother_create_method_string_case_string_value() -> None:
    value = NifMother.create(string_case='uppercase')

    assert value == value.upper()


@mark.unit_testing
def test_nif_mother_create_method_digit_control_first_letter() -> None:
    value = NifMother.create(first_letter='A')

    assert NifValueObject(value=value).value
    assert value[-1].isdigit()


@mark.unit_testing
def test_nif_mother_create_method_letter_control_first_letter() -> None:
    value = NifMother.create(first_letter='P')

    assert NifValueObject(value=value).value
    assert value[-1].isalpha()


@mark.unit_testing
def test_nif_mother_create_method_digit_or_letter_control_first_letter() -> None:
    value = NifMother.create(first_letter='C')

    assert NifValueObject(value=value).value
    assert value[-1].isalnum()


@mark.unit_testing
def test_nif_mother_create_method_invalid_first_letter_type() -> None:
    first_letter = NifMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'NifMother first_letter <<<{first_letter}>>> must be a string. Got <<<{type(first_letter).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        NifMother.create(first_letter=first_letter)


@mark.unit_testing
def test_nif_mother_create_method_invalid_first_letter_value() -> None:
    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern='NifMother first_letter <<<I>>> is not a valid Spanish company NIF first letter.'),
    ):
        NifMother.create(first_letter='I')


@mark.unit_testing
def test_nif_mother_invalid_type_method() -> None:
    assert type(NifMother.invalid_type()) is not str


@mark.unit_testing
def test_nif_mother_invalid_value_method() -> None:
    value = NifMother.invalid_value()

    assert type(value) is str
    assert not value.isprintable()
