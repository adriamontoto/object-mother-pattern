from ipaddress import IPv6Network
from re import escape

from pytest import mark, raises as assert_raises

from object_mother_pattern.mothers.internet import Ipv6NetworkMother


@mark.unit_testing
def test_ipv6_network_mother_create_method_happy_path() -> None:
    value = Ipv6NetworkMother.create()

    IPv6Network(address=value)


@mark.unit_testing
def test_ipv6_network_mother_create_method_value() -> None:
    value = Ipv6NetworkMother.create()

    assert Ipv6NetworkMother.create(value=value) == value


@mark.unit_testing
def test_ipv6_network_mother_create_method_invalid_value_type() -> None:
    value = Ipv6NetworkMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'Ipv6NetworkMother value <<<{value}>>> must be a string. Got <<<{type(value).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        Ipv6NetworkMother.create(value=value)


@mark.unit_testing
def test_ipv6_network_mother_create_method_invalid_value_format() -> None:
    value = Ipv6NetworkMother.invalid_value()

    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'Ipv6NetworkMother value <<<{value}>>> is not a valid IPv6 network.'),
    ):
        Ipv6NetworkMother.create(value=value)


@mark.unit_testing
def test_ipv6_network_mother_invalid_type_method() -> None:
    assert type(Ipv6NetworkMother.invalid_type()) is not str


@mark.unit_testing
def test_ipv6_network_mother_invalid_value_method() -> None:
    value = Ipv6NetworkMother.invalid_value()

    assert type(value) is str
    assert not value.isprintable()
