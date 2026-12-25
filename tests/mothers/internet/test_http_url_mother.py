from re import escape

from pytest import mark, raises as assert_raises
from value_object_pattern.usables.internet.uri import HttpUrlValueObject

from object_mother_pattern.mothers.internet import HttpUrlMother


@mark.unit_testing
def test_http_url_mother_create_method_happy_path() -> None:
    value = HttpUrlMother.create()

    assert type(value) is str
    assert HttpUrlValueObject(value=value).scheme == 'http'


@mark.unit_testing
def test_http_url_mother_create_method_value() -> None:
    value = HttpUrlMother.create()

    assert HttpUrlMother.create(value=value) == value


@mark.unit_testing
def test_http_url_mother_create_method_invalid_value_type() -> None:
    value = HttpUrlMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'HttpUrlMother value <<<{value}>>> must be a string. Got <<<{type(value).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        HttpUrlMother.create(value=value)


@mark.unit_testing
def test_http_url_mother_create_method_invalid_value_format() -> None:
    value = HttpUrlMother.invalid_value()

    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'HttpUrlMother value <<<{value}>>> is not a valid url.'),
    ):
        HttpUrlMother.create(value=value)


@mark.unit_testing
def test_http_url_mother_create_method_with_ipv4_host_type() -> None:
    value = HttpUrlMother.create(host_type='ipv4')

    assert HttpUrlValueObject(value=value).scheme == 'http'


@mark.unit_testing
def test_http_url_mother_invalid_type_method() -> None:
    assert type(HttpUrlMother.invalid_type()) is not str


@mark.unit_testing
def test_http_url_mother_invalid_value_method() -> None:
    value = HttpUrlMother.invalid_value()

    assert type(value) is str
    assert not value.isprintable()
