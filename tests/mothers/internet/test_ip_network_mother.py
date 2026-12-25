from ipaddress import ip_network

from pytest import mark, raises as assert_raises

from object_mother_pattern.mothers.internet import IpNetworkMother


@mark.unit_testing
def test_ip_network_mother_create_method_happy_path() -> None:
    value = IpNetworkMother.create()

    ip_network(address=value)


@mark.unit_testing
def test_ip_network_mother_create_method_value() -> None:
    value = IpNetworkMother.create()

    assert IpNetworkMother.create(value=value) == value


@mark.unit_testing
def test_ip_network_mother_create_method_invalid_value_type() -> None:
    with assert_raises(
        expected_exception=TypeError,
        match='IpNetworkMother value must be a string.',
    ):
        IpNetworkMother.create(value=IpNetworkMother.invalid_type())


@mark.unit_testing
def test_ip_network_mother_invalid_type_method() -> None:
    assert type(IpNetworkMother.invalid_type()) is not str


@mark.unit_testing
def test_ip_network_mother_invalid_value_method() -> None:
    value = IpNetworkMother.invalid_value()

    assert type(value) is str
    assert not value.isprintable()
