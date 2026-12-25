from re import escape

from pytest import mark, raises as assert_raises

from object_mother_pattern.mothers.internet import PortMother
from object_mother_pattern.mothers.primitives import IntegerMother


@mark.unit_testing
def test_port_mother_create_method_happy_path() -> None:
    value = PortMother.create()

    assert type(value) is int
    assert 0 <= value <= 65535


@mark.unit_testing
def test_port_mother_create_method_value() -> None:
    value = IntegerMother.create(min=0, max=65535)

    assert PortMother.create(value=value) == value


@mark.unit_testing
def test_port_mother_create_method_invalid_value_type() -> None:
    value = IntegerMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'PortMother value <<<{value}>>> must be an integer. Got <<<{type(value).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        PortMother.create(value=value)


@mark.unit_testing
def test_port_mother_create_method_invalid_value_format() -> None:
    value = PortMother.invalid_value()

    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'PortMother value <<<{value}>>> must be between 0 and 65535.'),
    ):
        PortMother.create(value=value)


@mark.unit_testing
def test_port_mother_invalid_type_method() -> None:
    assert type(PortMother.invalid_type()) is not int


@mark.unit_testing
def test_port_mother_ftp_data_method_happy_path() -> None:
    assert PortMother.ftp_data() == 20


@mark.unit_testing
def test_port_mother_ftp_control_method_happy_path() -> None:
    assert PortMother.ftp_control() == 21


@mark.unit_testing
def test_port_mother_ssh_method_happy_path() -> None:
    assert PortMother.ssh() == 22


@mark.unit_testing
def test_port_mother_telnet_method_happy_path() -> None:
    assert PortMother.telnet() == 23


@mark.unit_testing
def test_port_mother_smtp_method_happy_path() -> None:
    assert PortMother.smtp() == 25


@mark.unit_testing
def test_port_mother_dns_method_happy_path() -> None:
    assert PortMother.dns() == 53


@mark.unit_testing
def test_port_mother_dhcp_server_method_happy_path() -> None:
    assert PortMother.dhcp_server() == 67


@mark.unit_testing
def test_port_mother_dhcp_client_method_happy_path() -> None:
    assert PortMother.dhcp_client() == 68


@mark.unit_testing
def test_port_mother_http_method_happy_path() -> None:
    assert PortMother.http() == 80


@mark.unit_testing
def test_port_mother_pop3_method_happy_path() -> None:
    assert PortMother.pop3() == 110


@mark.unit_testing
def test_port_mother_ntp_method_happy_path() -> None:
    assert PortMother.ntp() == 123


@mark.unit_testing
def test_port_mother_imap_method_happy_path() -> None:
    assert PortMother.imap() == 143


@mark.unit_testing
def test_port_mother_snmp_monitor_method_happy_path() -> None:
    assert PortMother.snmp_monitor() == 161


@mark.unit_testing
def test_port_mother_snmp_trap_method_happy_path() -> None:
    assert PortMother.snmp_trap() == 162


@mark.unit_testing
def test_port_mother_ldap_method_happy_path() -> None:
    assert PortMother.ldap() == 389


@mark.unit_testing
def test_port_mother_https_method_happy_path() -> None:
    assert PortMother.https() == 443


@mark.unit_testing
def test_port_mother_doh_method_happy_path() -> None:
    assert PortMother.doh() == 443


@mark.unit_testing
def test_port_mother_smtps_method_happy_path() -> None:
    assert PortMother.smtps() == 465


@mark.unit_testing
def test_port_mother_imaps_method_happy_path() -> None:
    assert PortMother.imaps() == 993


@mark.unit_testing
def test_port_mother_pop3s_method_happy_path() -> None:
    assert PortMother.pop3s() == 995


@mark.unit_testing
def test_port_mother_openvpn_method_happy_path() -> None:
    assert PortMother.openvpn() == 1194


@mark.unit_testing
def test_port_mother_microsoft_sql_server_method_happy_path() -> None:
    assert PortMother.microsoft_sql_server() == 1433


@mark.unit_testing
def test_port_mother_oracle_method_happy_path() -> None:
    assert PortMother.oracle() == 1521


@mark.unit_testing
def test_port_mother_mysql_method_happy_path() -> None:
    assert PortMother.mysql() == 3306


@mark.unit_testing
def test_port_mother_mariadb_method_happy_path() -> None:
    assert PortMother.mariadb() == 3306


@mark.unit_testing
def test_port_mother_postgresql_method_happy_path() -> None:
    assert PortMother.postgresql() == 5432


@mark.unit_testing
def test_port_mother_rdp_method_happy_path() -> None:
    assert PortMother.rdp() == 3389


@mark.unit_testing
def test_port_mother_redis_method_happy_path() -> None:
    assert PortMother.redis() == 6379


@mark.unit_testing
def test_port_mother_minecraft_method_happy_path() -> None:
    assert PortMother.minecraft() == 25565


@mark.unit_testing
def test_port_mother_mongodb_method_happy_path() -> None:
    assert PortMother.mongodb() == 27017


@mark.unit_testing
def test_port_mother_wireguard_method_happy_path() -> None:
    assert PortMother.wireguard() == 51820


@mark.unit_testing
def test_port_mother_invalid_value_method() -> None:
    port = PortMother.invalid_value()

    assert type(port) is int
    assert port < 0 or port > 65535
