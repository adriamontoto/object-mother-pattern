from pytest import mark, raises as assert_raises
from value_object_pattern.usables.internet.uri import HttpsUrlValueObject

from object_mother_pattern.mothers.internet import HttpsUrlMother


@mark.unit_testing
def test_https_url_mother_create_method_happy_path() -> None:
    value = HttpsUrlMother.create()

    assert type(value) is str
    assert HttpsUrlValueObject(value=value).scheme == 'https'


@mark.unit_testing
def test_https_url_mother_create_method_value() -> None:
    value = HttpsUrlMother.create()

    assert HttpsUrlMother.create(value=value) == value


@mark.unit_testing
def test_https_url_mother_create_method_invalid_value_type() -> None:
    with assert_raises(
        expected_exception=TypeError,
        match='HttpsUrlMother value must be a string.',
    ):
        HttpsUrlMother.create(value=HttpsUrlMother.invalid_type())


@mark.unit_testing
def test_https_url_mother_create_method_with_ipv6_host_type() -> None:
    value = HttpsUrlMother.create(host_type='ipv6')

    assert HttpsUrlValueObject(value=value).scheme == 'https'


@mark.unit_testing
def test_https_url_mother_invalid_type_method() -> None:
    assert type(HttpsUrlMother.invalid_type()) is not str


@mark.unit_testing
def test_https_url_mother_invalid_value_method() -> None:
    value = HttpsUrlMother.invalid_value()

    assert type(value) is str
    assert not value.isprintable()
