from re import Pattern, compile as re_compile

from pytest import mark, raises as assert_raises

from object_mother_pattern.mothers import StringCase, StringMother
from object_mother_pattern.mothers.identifiers.countries.spain import DniMother

_DNI_REGEX: Pattern[str] = re_compile(pattern=r'^(\d{8})([A-Za-z])$')


@mark.unit_testing
def test_dni_mother_create_method_happy_path() -> None:
    value = DniMother.create()

    assert _DNI_REGEX.match(string=value) is not None


@mark.unit_testing
def test_dni_mother_create_method_value() -> None:
    value = DniMother.create()

    assert DniMother.create(value=value) == value


@mark.unit_testing
def test_dni_mother_create_method_invalid_value_type() -> None:
    with assert_raises(
        expected_exception=TypeError,
        match='DniMother value must be a string.',
    ):
        DniMother.create(value=DniMother.invalid_type())


@mark.unit_testing
def test_dni_mother_create_method_lowercase_case() -> None:
    value = DniMother.create(string_case=StringCase.LOWERCASE)

    assert value.islower()


@mark.unit_testing
def test_dni_mother_create_method_uppercase_case() -> None:
    value = DniMother.create(string_case=StringCase.UPPERCASE)

    assert value.isupper()


@mark.unit_testing
def test_dni_mother_create_method_mixed_case() -> None:
    value = DniMother.create(string_case=StringCase.MIXEDCASE)

    assert value[-1].islower() or value[-1].isupper()


@mark.unit_testing
def test_dni_mother_create_method_invalid_case() -> None:
    with assert_raises(
        expected_exception=TypeError,
        match='DniMother string_case must be a StringCase.',
    ):
        DniMother.create(string_case=StringMother.invalid_type())


@mark.unit_testing
def test_dni_mother_invalid_type_method() -> None:
    assert type(DniMother.invalid_type()) is not str


@mark.unit_testing
def test_dni_mother_invalid_value_method() -> None:
    invalid_dni = DniMother.invalid_value()

    assert type(invalid_dni) is str
    assert not invalid_dni.isprintable()
