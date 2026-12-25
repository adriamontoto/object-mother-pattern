from re import escape

from pytest import mark, raises as assert_raises
from value_object_pattern.usables.internet.uri import HttpHttpsUrlValueObject

from object_mother_pattern.mothers.internet import HttpHttpsUrlMother


@mark.unit_testing
def test_http_https_url_mother_create_method_happy_path() -> None:
    value = HttpHttpsUrlMother.create()

    assert type(value) is str
    assert HttpHttpsUrlValueObject(value=value).scheme in ('http', 'https')


@mark.unit_testing
def test_http_https_url_mother_create_method_value() -> None:
    value = HttpHttpsUrlMother.create()

    assert HttpHttpsUrlMother.create(value=value) == value


@mark.unit_testing
def test_http_https_url_mother_create_method_invalid_value_type() -> None:
    value = HttpHttpsUrlMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'HttpHttpsUrlMother value <<<{value}>>> must be a string. Got <<<{type(value).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        HttpHttpsUrlMother.create(value=value)


@mark.unit_testing
def test_http_https_url_mother_create_method_invalid_value_format() -> None:
    value = HttpHttpsUrlMother.invalid_value()

    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'HttpHttpsUrlMother value <<<{value}>>> is not a valid url.'),
    ):
        HttpHttpsUrlMother.create(value=value)


@mark.unit_testing
def test_http_https_url_mother_create_method_with_domain_host_type() -> None:
    value = HttpHttpsUrlMother.create(host_type='domain')

    assert HttpHttpsUrlValueObject(value=value).scheme in ('http', 'https')


@mark.unit_testing
def test_http_https_url_mother_invalid_type_method() -> None:
    assert type(HttpHttpsUrlMother.invalid_type()) is not str


@mark.unit_testing
def test_http_https_url_mother_invalid_value_method() -> None:
    value = HttpHttpsUrlMother.invalid_value()

    assert type(value) is str
    assert not value.isprintable()
