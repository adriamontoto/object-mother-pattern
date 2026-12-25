from re import escape

from pytest import mark, raises as assert_raises
from value_object_pattern.usables.internet import MediaTypeValueObject

from object_mother_pattern.mothers.internet import MediaTypeMother


@mark.unit_testing
def test_media_type_mother_create_method_happy_path() -> None:
    for _ in range(100):
        value = MediaTypeMother.create()

        assert type(value) is str
        assert MediaTypeValueObject(value=value).value == value


@mark.unit_testing
def test_media_type_mother_create_method_has_no_parameters() -> None:
    assert MediaTypeValueObject(value=MediaTypeMother.create()).parameters == {}


@mark.unit_testing
def test_media_type_mother_with_parameters_method() -> None:
    value = MediaTypeMother.with_parameters()
    media_type = MediaTypeValueObject(value=value)

    assert media_type.value == value
    assert media_type.top_level_type == 'text'
    assert set(media_type.parameters) == {'charset'}


@mark.unit_testing
def test_media_type_mother_create_method_value() -> None:
    value = MediaTypeMother.create()

    assert MediaTypeMother.create(value=value) == value


@mark.unit_testing
def test_media_type_mother_create_method_invalid_value_type() -> None:
    value = MediaTypeMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'MediaTypeMother value <<<{value}>>> must be a string. Got <<<{type(value).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        MediaTypeMother.create(value=value)


@mark.unit_testing
def test_media_type_mother_create_method_invalid_value_format() -> None:
    value = MediaTypeMother.invalid_value()

    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'MediaTypeMother value <<<{value}>>> is not a valid HTTP media type.'),
    ):
        MediaTypeMother.create(value=value)


@mark.unit_testing
def test_media_type_mother_invalid_type_method() -> None:
    assert type(MediaTypeMother.invalid_type()) is not str


@mark.unit_testing
def test_media_type_mother_invalid_value_method() -> None:
    value = MediaTypeMother.invalid_value()

    assert type(value) is str
    assert not value.isprintable()
