from re import escape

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
    value = NussMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'NussMother value <<<{value}>>> must be a string. Got <<<{type(value).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        NussMother.create(value=value)


@mark.unit_testing
def test_nuss_mother_create_method_invalid_value_format() -> None:
    value = NussMother.invalid_value()

    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'NussMother value <<<{value}>>> is not a valid Spanish Social Security Number.'),
    ):
        NussMother.create(value=value)


@mark.unit_testing
def test_nuss_mother_invalid_type_method() -> None:
    assert type(NussMother.invalid_type()) is not str


@mark.unit_testing
def test_nuss_mother_invalid_value_method() -> None:
    value = NussMother.invalid_value()

    assert type(value) is str
    assert not value.isprintable()
