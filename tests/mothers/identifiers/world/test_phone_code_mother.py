from re import escape

from pytest import mark, raises as assert_raises
from value_object_pattern.usables.identifiers.world import PhoneCodeValueObject

from object_mother_pattern.mothers.identifiers.world import PhoneCodeMother
from object_mother_pattern.mothers.identifiers.world.utils import get_phone_codes


@mark.unit_testing
def test_phone_code_mother_create_method_happy_path() -> None:
    value = PhoneCodeMother.create()

    assert type(value) is str
    assert PhoneCodeValueObject(value=value).value == value.lstrip('+')


@mark.unit_testing
def test_phone_code_mother_create_method_value_in_phone_codes() -> None:
    value = PhoneCodeMother.create()

    assert value in get_phone_codes()


@mark.unit_testing
def test_phone_code_mother_create_method_format() -> None:
    value = PhoneCodeMother.create()

    assert value.startswith('+')
    assert value[1:].isdigit()
    assert 2 <= len(value) <= 4


@mark.unit_testing
def test_phone_code_mother_create_method_value() -> None:
    value = PhoneCodeMother.create()

    assert PhoneCodeMother.create(value=value) == value


@mark.unit_testing
def test_phone_code_mother_create_method_invalid_value_type() -> None:
    value = PhoneCodeMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'PhoneCodeMother value <<<{value}>>> must be a string. Got <<<{type(value).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        PhoneCodeMother.create(value=value)


@mark.unit_testing
def test_phone_code_mother_create_method_invalid_value_format() -> None:
    value = PhoneCodeMother.invalid_value()

    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'PhoneCodeMother value <<<{value}>>> is not a valid phone code.'),
    ):
        PhoneCodeMother.create(value=value)


@mark.unit_testing
def test_phone_code_mother_invalid_type_method() -> None:
    assert type(PhoneCodeMother.invalid_type()) is not str


@mark.unit_testing
def test_phone_code_mother_invalid_value_method() -> None:
    value = PhoneCodeMother.invalid_value()

    assert type(value) is str
    assert not value.isprintable()
