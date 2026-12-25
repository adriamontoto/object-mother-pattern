from pytest import mark, raises as assert_raises
from value_object_pattern.usables.identifiers.world.europe.spain import NussValueObject

from object_mother_pattern.mothers.identifiers.countries.spain import NussMother


@mark.unit_testing
def test_nuss_mother_create_method_happy_path() -> None:
    value = NussMother.create()

    assert type(value) is str
    assert NussValueObject(value=value).value == value


@mark.unit_testing
def test_nuss_mother_create_method_value() -> None:
    value = NussMother.create()

    assert NussMother.create(value=value) == value


@mark.unit_testing
def test_nuss_mother_create_method_invalid_value_type() -> None:
    with assert_raises(
        expected_exception=TypeError,
        match='NussMother value must be a string.',
    ):
        NussMother.create(value=NussMother.invalid_type())


@mark.unit_testing
def test_nuss_mother_invalid_type_method() -> None:
    assert type(NussMother.invalid_type()) is not str


@mark.unit_testing
def test_nuss_mother_invalid_value_method() -> None:
    value = NussMother.invalid_value()

    assert type(value) is str
    assert not value.isprintable()
