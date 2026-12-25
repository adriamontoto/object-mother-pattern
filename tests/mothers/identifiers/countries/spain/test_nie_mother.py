from re import Pattern, compile as re_compile, escape

from pytest import mark, raises as assert_raises

from object_mother_pattern.mothers import StringCase, StringMother
from object_mother_pattern.mothers.identifiers.countries.spain import NieMother

_NIE_REGEX: Pattern[str] = re_compile(pattern=r'^([XYZxyz])(\d{7})([A-Za-z])$')


@mark.unit_testing
def test_nie_mother_create_method_happy_path() -> None:
    value = NieMother.create()

    assert _NIE_REGEX.match(string=value) is not None


@mark.unit_testing
def test_nie_mother_create_method_value() -> None:
    value = NieMother.create()

    assert NieMother.create(value=value) == value


@mark.unit_testing
def test_nie_mother_create_method_invalid_value_type() -> None:
    value = NieMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'NieMother value <<<{value}>>> must be a string. Got <<<{type(value).__name__}>>> type.'),
    ):
        NieMother.create(value=value)


@mark.unit_testing
def test_nie_mother_create_method_invalid_value_format() -> None:
    value = NieMother.invalid_value()

    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'NieMother value <<<{value}>>> is not a valid Spanish NIE.'),
    ):
        NieMother.create(value=value)


@mark.unit_testing
def test_nie_mother_create_method_lowercase_case() -> None:
    value = NieMother.create(string_case=StringCase.LOWERCASE)

    assert value.islower()


@mark.unit_testing
def test_nie_mother_create_method_uppercase_case() -> None:
    value = NieMother.create(string_case=StringCase.UPPERCASE)

    assert value.isupper()


@mark.unit_testing
def test_nie_mother_create_method_mixed_case() -> None:
    value = NieMother.create(string_case=StringCase.MIXEDCASE)

    assert all(char.islower() or char.isupper() or char.isdigit() for char in value)


@mark.unit_testing
def test_nie_mother_create_method_invalid_case() -> None:
    string_case = StringMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'NieMother string_case <<<{string_case}>>> must be from the enumeration <<<StringCase>>>. Got <<<{type(string_case).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        NieMother.create(string_case=string_case)


@mark.unit_testing
def test_nie_mother_create_method_string_case_string_value() -> None:
    value = NieMother.create(string_case='uppercase')

    assert value == value.upper()


@mark.unit_testing
def test_nie_mother_invalid_type_method() -> None:
    assert type(NieMother.invalid_type()) is not str


@mark.unit_testing
def test_nie_mother_invalid_value_method() -> None:
    invalid_nie = NieMother.invalid_value()

    assert type(invalid_nie) is str
    assert not invalid_nie.isprintable()
