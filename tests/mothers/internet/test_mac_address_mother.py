from pytest import mark, raises as assert_raises

from object_mother_pattern.mothers import StringCase, StringMother
from object_mother_pattern.mothers.internet import MacAddressMother
from object_mother_pattern.mothers.internet.mac_address_mother import MacAddressFormat


@mark.unit_testing
def test_mac_address_mother_create_method_happy_path() -> None:
    value = MacAddressMother.create()

    assert type(value) is str
    assert len(value) == 12 or len(value) == 14 or len(value) == 17


@mark.unit_testing
def test_mac_address_mother_create_method_value() -> None:
    value = MacAddressMother.create()

    assert MacAddressMother.create(value=value) == value


@mark.unit_testing
def test_mac_address_mother_create_method_invalid_value_type() -> None:
    with assert_raises(
        expected_exception=TypeError,
        match='MacAddressMother value must be a string.',
    ):
        MacAddressMother.create(value=MacAddressMother.invalid_type())


@mark.unit_testing
def test_mac_address_mother_create_method_lowercase_case() -> None:
    value = MacAddressMother.create(string_case=StringCase.LOWERCASE)

    value = ''.join(char for char in value if char not in (':', '-', ' ', '.', ' '))
    assert value.islower() or value.isdigit() or value == '000000000000'


@mark.unit_testing
def test_mac_address_mother_create_method_uppercase_case() -> None:
    value = MacAddressMother.create(string_case=StringCase.UPPERCASE)

    value = ''.join(char for char in value if char not in (':', '-', ' ', '.', ' '))
    assert value.isupper() or value.isdigit() or value == '000000000000'


@mark.unit_testing
def test_mac_address_mother_create_method_mixed_case() -> None:
    value = MacAddressMother.create(string_case=StringCase.MIXEDCASE)

    value = ''.join(char for char in value if char not in (':', '-', ' ', '.', ' '))
    assert all(char.islower() or char.isupper() or char.isdigit() for char in value) or value == '000000000000'


@mark.unit_testing
def test_mac_address_mother_create_method_invalid_case() -> None:
    with assert_raises(
        expected_exception=ValueError,
        match='MacAddressMother string_case must be a StringCase.',
    ):
        MacAddressMother.create(string_case=StringMother.invalid_type())


@mark.unit_testing
def test_mac_address_mother_create_method_raw_format() -> None:
    value = MacAddressMother.create(mac_format=MacAddressFormat.RAW)

    assert len(value) == 12
    assert all(char.isalnum() for char in value)
    assert all(separator not in value for separator in (':', '-', ' ', '.', ' '))


@mark.unit_testing
def test_mac_address_mother_create_method_universal_format() -> None:
    value = MacAddressMother.create(mac_format=MacAddressFormat.UNIVERSAL)

    assert len(value) == 17
    assert value.count(':') == 5
    value = ''.join(char for char in value if char not in (':', '-', ' ', '.', ' '))
    assert all(char.isalnum() for char in value)


@mark.unit_testing
def test_mac_address_mother_create_method_windows_format() -> None:
    value = MacAddressMother.create(mac_format=MacAddressFormat.WINDOWS)

    assert len(value) == 17
    assert value.count('-') == 5
    value = ''.join(char for char in value if char not in (':', '-', ' ', '.', ' '))
    assert all(char.isalnum() for char in value)


@mark.unit_testing
def test_mac_address_mother_create_method_cisco_format() -> None:
    value = MacAddressMother.create(mac_format=MacAddressFormat.CISCO)

    assert value.count('.') == 2
    value = ''.join(char for char in value if char not in (':', '-', ' ', '.', ' '))
    assert all(char.isalnum() for char in value)


@mark.unit_testing
def test_mac_address_mother_create_method_space_format() -> None:
    value = MacAddressMother.create(mac_format=MacAddressFormat.SPACE)

    assert len(value) == 17
    assert value.count(' ') == 5
    value = ''.join(char for char in value if char not in (':', '-', ' ', '.', ' '))
    assert all(char.isalnum() for char in value)


@mark.unit_testing
def test_mac_address_mother_create_method_null_format() -> None:
    value = MacAddressMother.create(mac_format=MacAddressFormat.NULL)

    assert value == '00:00:00:00:00:00'


@mark.unit_testing
def test_mac_address_mother_create_method_broadcast_format() -> None:
    value = MacAddressMother.create(mac_format=MacAddressFormat.BROADCAST)

    assert value.upper() == 'FF:FF:FF:FF:FF:FF'


@mark.unit_testing
def test_mac_address_mother_create_method_invalid_format() -> None:
    with assert_raises(
        expected_exception=ValueError,
        match='MacAddressMother mac_format must be a MacAddressFormat.',
    ):
        MacAddressMother.create(mac_format=StringMother.invalid_type())


@mark.unit_testing
def test_mac_address_mother_lowercase_method() -> None:
    value = MacAddressMother.lowercase()

    assert type(value) is str
    value = ''.join(char for char in value if char not in (':', '-', ' ', '.', ' '))
    assert value.islower() or value.isdigit() or value == '000000000000'


@mark.unit_testing
def test_mac_address_mother_uppercase_method() -> None:
    value = MacAddressMother.uppercase()

    assert type(value) is str
    value = ''.join(char for char in value if char not in (':', '-', ' ', '.', ' '))
    assert value.isupper() or value.isdigit() or value == '000000000000'


@mark.unit_testing
def test_mac_address_mother_mixed_method() -> None:
    value = MacAddressMother.mixed()

    assert type(value) is str
    value = ''.join(char for char in value if char not in (':', '-', ' ', '.', ' '))
    assert all(char.islower() or char.isupper() or char.isdigit() for char in value) or value == '000000000000'


@mark.unit_testing
def test_mac_address_mother_raw_format_method() -> None:
    value = MacAddressMother.raw_format()

    assert type(value) is str
    assert len(value) == 12
    assert all(char.isalnum() for char in value)
    assert all(separator not in value for separator in (':', '-', ' ', '.', ' '))


@mark.unit_testing
def test_mac_address_mother_universal_format_method() -> None:
    value = MacAddressMother.universal_format()

    assert type(value) is str
    assert len(value) == 17
    assert value.count(':') == 5
    assert all(char.isalnum() or char == ':' for char in value)


@mark.unit_testing
def test_mac_address_mother_windows_format_method() -> None:
    value = MacAddressMother.windows_format()

    assert type(value) is str
    assert len(value) == 17
    assert value.count('-') == 5
    assert all(char.isalnum() or char == '-' for char in value)


@mark.unit_testing
def test_mac_address_mother_cisco_format_method() -> None:
    value = MacAddressMother.cisco_format()

    assert type(value) is str
    assert len(value) == 14
    assert value.count('.') == 2
    assert all(char.isalnum() or char == '.' for char in value)


@mark.unit_testing
def test_mac_address_mother_space_format_method() -> None:
    value = MacAddressMother.space_format()

    assert type(value) is str
    assert len(value) == 17
    assert value.count(' ') == 5
    assert all(char.isalnum() or char == ' ' for char in value)


@mark.unit_testing
def test_mac_address_mother_null_method() -> None:
    value = MacAddressMother.null()

    assert type(value) is str
    assert value == '00:00:00:00:00:00'


@mark.unit_testing
def test_mac_address_mother_broadcast_method() -> None:
    value = MacAddressMother.broadcast()

    assert type(value) is str
    assert value == 'FF:FF:FF:FF:FF:FF'


@mark.unit_testing
def test_mac_address_mother_invalid_value_method() -> None:
    value = MacAddressMother.invalid_value()

    assert type(value) is str
    assert not value.isprintable()


@mark.unit_testing
def test_mac_address_mother_invalid_type_method() -> None:
    value = MacAddressMother.invalid_type()

    assert type(value) is not str
