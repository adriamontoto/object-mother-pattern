from ipaddress import IPv4Network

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
    with assert_raises(
        expected_exception=TypeError,
        match='Ipv4NetworkMother value must be a string.',
    ):
        Ipv4NetworkMother.create(value=Ipv4NetworkMother.invalid_type())


@mark.unit_testing
def test_ipv4_network_mother_invalid_type_method() -> None:
    assert type(Ipv4NetworkMother.invalid_type()) is not str


@mark.unit_testing
def test_ipv4_network_mother_invalid_value_method() -> None:
    value = Ipv4NetworkMother.invalid_value()

    assert type(value) is str
    assert not value.isprintable()
