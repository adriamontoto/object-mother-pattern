from re import escape

from pytest import mark, raises as assert_raises
from value_object_pattern.usables.identifiers.world.europe.spain import PassportValueObject

from object_mother_pattern.mothers import StringCase, StringMother
from object_mother_pattern.mothers.identifiers.countries.spain import PassportMother


@mark.unit_testing
def test_passport_mother_create_method_happy_path() -> None:
    value = PassportMother.create()

    assert type(value) is str
    assert PassportValueObject(value=value).value


@mark.unit_testing
def test_passport_mother_create_method_value() -> None:
    value = PassportMother.create()

    assert PassportMother.create(value=value) == value


@mark.unit_testing
def test_passport_mother_create_method_invalid_value_type() -> None:
    value = PassportMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'PassportMother value <<<{value}>>> must be a string. Got <<<{type(value).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        PassportMother.create(value=value)


@mark.unit_testing
def test_passport_mother_create_method_invalid_value_format() -> None:
    value = PassportMother.invalid_value()

    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'PassportMother value <<<{value}>>> is not a valid Spanish passport.'),
    ):
        PassportMother.create(value=value)


@mark.unit_testing
def test_passport_mother_create_method_lowercase_case() -> None:
    value = PassportMother.create(string_case=StringCase.LOWERCASE)

    assert PassportValueObject(value=value).value
    assert value == value.lower()


@mark.unit_testing
def test_passport_mother_create_method_uppercase_case() -> None:
    value = PassportMother.create(string_case=StringCase.UPPERCASE)

    assert PassportValueObject(value=value).value
    assert value == value.upper()


@mark.unit_testing
def test_passport_mother_create_method_mixed_case() -> None:
    value = PassportMother.create(string_case=StringCase.MIXEDCASE)

    assert PassportValueObject(value=value).value
    assert value.isalnum()


@mark.unit_testing
def test_passport_mother_create_method_invalid_case() -> None:
    string_case = StringMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'PassportMother string_case <<<{string_case}>>> must be from the enumeration <<<StringCase>>>. Got <<<{type(string_case).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        PassportMother.create(string_case=string_case)


@mark.unit_testing
def test_passport_mother_create_method_string_case_string_value() -> None:
    value = PassportMother.create(string_case='uppercase')

    assert value == value.upper()


@mark.unit_testing
def test_passport_mother_invalid_type_method() -> None:
    assert type(PassportMother.invalid_type()) is not str


@mark.unit_testing
def test_passport_mother_invalid_value_method() -> None:
    value = PassportMother.invalid_value()

    assert type(value) is str
    assert not value.isprintable()
