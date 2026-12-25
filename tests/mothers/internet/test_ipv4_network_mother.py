from ipaddress import IPv4Network
from re import escape

from pytest import mark, raises as assert_raises

from object_mother_pattern.mothers.internet import Ipv4NetworkMother


@mark.unit_testing
def test_ipv4_network_mother_create_method_happy_path() -> None:
    value = Ipv4NetworkMother.create()

    IPv4Network(address=value)


@mark.unit_testing
def test_ipv4_network_mother_create_method_value() -> None:
    value = Ipv4NetworkMother.create()

    assert Ipv4NetworkMother.create(value=value) == value


@mark.unit_testing
def test_ipv4_network_mother_create_method_invalid_value_type() -> None:
    value = Ipv4NetworkMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'Ipv4NetworkMother value <<<{value}>>> must be a string. Got <<<{type(value).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        Ipv4NetworkMother.create(value=value)


@mark.unit_testing
def test_ipv4_network_mother_create_method_invalid_value_format() -> None:
    value = Ipv4NetworkMother.invalid_value()

    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'Ipv4NetworkMother value <<<{value}>>> is not a valid IPv4 network.'),
    ):
        Ipv4NetworkMother.create(value=value)


@mark.unit_testing
def test_ipv4_network_mother_invalid_type_method() -> None:
    assert type(Ipv4NetworkMother.invalid_type()) is not str


@mark.unit_testing
def test_ipv4_network_mother_invalid_value_method() -> None:
    value = Ipv4NetworkMother.invalid_value()

    assert type(value) is str
    assert not value.isprintable()
