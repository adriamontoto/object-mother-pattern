from pytest import mark, raises as assert_raises
from value_object_pattern.usables.identifiers.world.europe.spain import PhoneNumberValueObject

from object_mother_pattern.mothers.identifiers.countries.spain import PhoneNumberMother


@mark.unit_testing
def test_phone_number_mother_create_method_happy_path() -> None:
    value = PhoneNumberMother.create()
    phone_number = PhoneNumberValueObject(value=value)

    assert type(value) is str
    assert phone_number.value.split()[1][0] in '6789'


@mark.unit_testing
def test_phone_number_mother_create_method_value() -> None:
    value = PhoneNumberMother.create()

    assert PhoneNumberMother.create(value=value) == value


@mark.unit_testing
def test_phone_number_mother_create_method_invalid_value_type() -> None:
    with assert_raises(
        expected_exception=TypeError,
        match='PhoneNumberMother value must be a string.',
    ):
        PhoneNumberMother.create(value=PhoneNumberMother.invalid_type())


@mark.unit_testing
def test_phone_number_mother_create_method_has_no_surrounding_whitespace() -> None:
    value = PhoneNumberMother.create()

    assert value == value.strip()


@mark.unit_testing
def test_phone_number_mother_mobile_method_happy_path() -> None:
    value = PhoneNumberMother.mobile()
    phone_number = PhoneNumberValueObject(value=value)

    assert type(value) is str
    assert phone_number.value.split()[1][0] in '67'


@mark.unit_testing
def test_phone_number_mother_landline_method_happy_path() -> None:
    value = PhoneNumberMother.landline()
    phone_number = PhoneNumberValueObject(value=value)

    assert type(value) is str
    assert phone_number.value.split()[1][0] in '89'


@mark.unit_testing
def test_phone_number_mother_with_plus_34_prefix_method_happy_path() -> None:
    value = PhoneNumberMother.with_plus_34_prefix()
    phone_number = PhoneNumberValueObject(value=value)

    assert value.startswith('+34 ')
    assert phone_number.value.split()[1][0] in '6789'


@mark.unit_testing
def test_phone_number_mother_with_34_prefix_method_happy_path() -> None:
    value = PhoneNumberMother.with_34_prefix()
    phone_number = PhoneNumberValueObject(value=value)

    assert value.startswith('34 ')
    assert phone_number.value.split()[1][0] in '6789'


@mark.unit_testing
def test_phone_number_mother_with_0034_prefix_method_happy_path() -> None:
    value = PhoneNumberMother.with_0034_prefix()
    phone_number = PhoneNumberValueObject(value=value)

    assert value.startswith('0034 ')
    assert phone_number.value.split()[1][0] in '6789'


@mark.unit_testing
def test_phone_number_mother_without_country_code_method_happy_path() -> None:
    value = PhoneNumberMother.without_country_code()
    phone_number = PhoneNumberValueObject(value=value)

    assert value[0] in '6789'
    assert len(value.replace(' ', '').replace('-', '')) == 9
    assert phone_number.value.split()[1][0] == value[0]


@mark.unit_testing
def test_phone_number_mother_invalid_type_method() -> None:
    assert type(PhoneNumberMother.invalid_type()) is not str


@mark.unit_testing
def test_phone_number_mother_invalid_value_method() -> None:
    value = PhoneNumberMother.invalid_value()

    assert type(value) is str
    assert not value.isprintable()
