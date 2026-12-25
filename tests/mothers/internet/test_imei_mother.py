from pytest import mark, raises as assert_raises
from value_object_pattern.usables.internet.mobile import ImeiValueObject

from object_mother_pattern.mothers.internet import ImeiMother


@mark.unit_testing
def test_imei_mother_create_method_happy_path() -> None:
    value = ImeiMother.create()

    assert type(value) is str
    assert ImeiValueObject(value=value).value == value


@mark.unit_testing
def test_imei_mother_create_method_value() -> None:
    value = ImeiMother.create()

    assert ImeiMother.create(value=value) == value


@mark.unit_testing
def test_imei_mother_create_method_invalid_value_type() -> None:
    with assert_raises(
        expected_exception=TypeError,
        match='ImeiMother value must be a string.',
    ):
        ImeiMother.create(value=ImeiMother.invalid_type())


@mark.unit_testing
def test_imei_mother_invalid_type_method() -> None:
    assert type(ImeiMother.invalid_type()) is not str


@mark.unit_testing
def test_imei_mother_invalid_value_method() -> None:
    value = ImeiMother.invalid_value()

    assert type(value) is str
    assert not value.isprintable()
