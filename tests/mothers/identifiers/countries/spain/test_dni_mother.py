from re import Pattern, compile as re_compile, escape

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
    value = DniMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'DniMother value <<<{value}>>> must be a string. Got <<<{type(value).__name__}>>> type.'),
    ):
        DniMother.create(value=value)


@mark.unit_testing
def test_dni_mother_create_method_invalid_value_format() -> None:
    value = DniMother.invalid_value()

    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'DniMother value <<<{value}>>> is not a valid Spanish DNI.'),
    ):
        DniMother.create(value=value)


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
    string_case = StringMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'DniMother string_case <<<{string_case}>>> must be from the enumeration <<<StringCase>>>. Got <<<{type(string_case).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        DniMother.create(string_case=string_case)


@mark.unit_testing
def test_dni_mother_create_method_string_case_string_value() -> None:
    value = DniMother.create(string_case='uppercase')

    assert value == value.upper()


@mark.unit_testing
def test_dni_mother_invalid_type_method() -> None:
    assert type(DniMother.invalid_type()) is not str


@mark.unit_testing
def test_dni_mother_invalid_value_method() -> None:
    invalid_dni = DniMother.invalid_value()

    assert type(invalid_dni) is str
    assert not invalid_dni.isprintable()
