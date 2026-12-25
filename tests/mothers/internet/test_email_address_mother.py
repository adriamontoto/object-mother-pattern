from re import escape
from typing import Any

from pytest import MonkeyPatch, mark, raises as assert_raises

from object_mother_pattern.mothers import IntegerMother, StringCase, StringMother
from object_mother_pattern.mothers.internet import DomainMother, EmailAddressMother
from object_mother_pattern.mothers.people import UsernameMother


def _domain_factory_that_fails() -> Any:
    def factory(cls: type[DomainMother], /, **kwargs: object) -> str:
        raise ValueError

    return classmethod(factory)


def _domain_factory_that_returns_one_oversized_domain() -> Any:
    calls = 0

    def factory(cls: type[DomainMother], /, **kwargs: object) -> str:
        nonlocal calls
        calls += 1
        if calls == 1:
            return 'x' * 254

        return 'example.com'

    return classmethod(factory)


def _long_username_factory(cls: type[UsernameMother], /, **kwargs: object) -> str:
    return 'x' * 65


def _oversized_rfc_domain_factory(cls: type[DomainMother]) -> str:
    return 'x' * 254


def _assert_valid_email(value: str, *, min_length: int = 7, max_length: int = 254) -> None:
    local_part, domain_part = value.split('@')

    assert type(value) is str
    assert min_length <= len(value) <= max_length
    assert value.count('@') == 1
    assert 1 <= len(local_part) <= 64
    assert '.' in domain_part


@mark.unit_testing
def test_email_address_mother_create_method_happy_path() -> None:
    _assert_valid_email(EmailAddressMother.create(), min_length=8, max_length=64)


@mark.unit_testing
def test_email_address_mother_create_method_with_value() -> None:
    value = 'ada@example.com'

    assert EmailAddressMother.create(value=value) == value


@mark.unit_testing
def test_email_address_mother_create_method_invalid_value_type() -> None:
    value = EmailAddressMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'EmailAddressMother value <<<{value}>>> must be a string. Got <<<{type(value).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        EmailAddressMother.create(value=value)


@mark.unit_testing
def test_email_address_mother_create_method_invalid_value_format() -> None:
    value = EmailAddressMother.invalid_value()

    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'EmailAddressMother value <<<{value}>>> must contain a single "@" symbol.'),
    ):
        EmailAddressMother.create(value=value)


@mark.unit_testing
def test_email_address_mother_create_method_invalid_min_length_type() -> None:
    min_length = IntegerMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'EmailAddressMother min_length <<<{min_length}>>> must be an integer. Got <<<{type(min_length).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        EmailAddressMother.create(min_length=min_length)


@mark.unit_testing
def test_email_address_mother_create_method_invalid_max_length_type() -> None:
    max_length = IntegerMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'EmailAddressMother max_length <<<{max_length}>>> must be an integer. Got <<<{type(max_length).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        EmailAddressMother.create(max_length=max_length)


@mark.unit_testing
def test_email_address_mother_create_method_min_length_too_small() -> None:
    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern='EmailAddressMother min_length <<<5>>> must be greater than or equal to <<<7>>>.'),
    ):
        EmailAddressMother.create(min_length=5)


@mark.unit_testing
def test_email_address_mother_create_method_max_length_too_large() -> None:
    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern='EmailAddressMother max_length <<<255>>> must be lower than or equal to <<<254>>>.'),
    ):
        EmailAddressMother.create(max_length=255)


@mark.unit_testing
def test_email_address_mother_create_method_min_length_greater_than_max_length() -> None:
    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern='EmailAddressMother min_length <<<20>>> must be lower than or equal to max_length <<<10>>>.'),  # noqa: E501
    ):  # fmt: skip
        EmailAddressMother.create(min_length=20, max_length=10)


@mark.unit_testing
def test_email_address_mother_create_method_with_domain() -> None:
    value = EmailAddressMother.create(domain='example.com', string_case=StringCase.LOWERCASE)

    assert value.endswith('@example.com')
    assert value.split('@')[0].islower()


@mark.unit_testing
def test_email_address_mother_create_method_invalid_domain_type() -> None:
    domain = EmailAddressMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'EmailAddressMother domain <<<{domain}>>> must be a string. Got <<<{type(domain).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        EmailAddressMother.create(domain=domain)


@mark.unit_testing
def test_email_address_mother_create_method_domain_too_long() -> None:
    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern='EmailAddressMother domain <<<example.com>>> does not fit in an email address with length between <<<8>>> and <<<8>>>.'),  # noqa: E501
    ):  # fmt: skip
        EmailAddressMother.create(min_length=8, max_length=8, domain='example.com')


@mark.unit_testing
def test_email_address_mother_create_method_string_case_uppercase() -> None:
    value = EmailAddressMother.create(domain='example.com', string_case=StringCase.UPPERCASE)

    assert value.split('@')[0].isupper()


@mark.unit_testing
def test_email_address_mother_create_method_string_case_mixedcase() -> None:
    _assert_valid_email(EmailAddressMother.create(domain='example.com', string_case=StringCase.MIXEDCASE))


@mark.unit_testing
def test_email_address_mother_create_method_invalid_string_case_type() -> None:
    string_case = StringMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'EmailAddressMother string_case <<<{string_case}>>> must be from the enumeration <<<StringCase>>>. Got <<<{type(string_case).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        EmailAddressMother.create(string_case=string_case)


@mark.unit_testing
def test_email_address_mother_create_method_string_case_string_value() -> None:
    value = EmailAddressMother.create(string_case='uppercase')

    assert value == value.upper()


@mark.unit_testing
def test_email_address_mother_create_method_fallback_exact_short_length(monkeypatch: MonkeyPatch) -> None:
    monkeypatch.setattr(DomainMother, 'create', _domain_factory_that_fails())

    assert EmailAddressMother.create(min_length=7, max_length=7, string_case=StringCase.LOWERCASE) == 'xx@a.co'
    assert len(EmailAddressMother.create(min_length=10, max_length=10, string_case=StringCase.LOWERCASE)) == 10
    assert len(EmailAddressMother.create(min_length=12, max_length=12, string_case=StringCase.LOWERCASE)) == 12


@mark.unit_testing
def test_email_address_mother_create_method_retries_oversized_generated_domain(monkeypatch: MonkeyPatch) -> None:
    monkeypatch.setattr(DomainMother, 'create', _domain_factory_that_returns_one_oversized_domain())

    _assert_valid_email(
        EmailAddressMother.create(min_length=8, max_length=20, string_case=StringCase.LOWERCASE),
        min_length=8,
        max_length=20,
    )


@mark.unit_testing
def test_email_address_mother_create_method_fallback_exact_long_length(monkeypatch: MonkeyPatch) -> None:
    monkeypatch.setattr(DomainMother, 'create', _domain_factory_that_fails())

    assert len(EmailAddressMother.create(min_length=75, max_length=75, string_case=StringCase.LOWERCASE)) == 75
    assert len(EmailAddressMother.create(min_length=100, max_length=100, string_case=StringCase.LOWERCASE)) == 100


@mark.unit_testing
def test_email_address_mother_create_method_fallback_range(monkeypatch: MonkeyPatch) -> None:
    monkeypatch.setattr(DomainMother, 'create', _domain_factory_that_fails())

    _assert_valid_email(
        EmailAddressMother.create(min_length=7, max_length=8, string_case=StringCase.LOWERCASE),
        min_length=7,
        max_length=8,
    )


@mark.unit_testing
def test_email_address_mother_generate_local_part_method_rejects_long_values(monkeypatch: MonkeyPatch) -> None:
    monkeypatch.setattr(UsernameMother, 'create', classmethod(_long_username_factory))

    local_part = _long_username_factory(UsernameMother)

    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'EmailAddressMother local_part <<<{local_part}>>> is too long. Maximum length is <<<64>>>. Got length <<<{len(local_part)}>>>.'),  # noqa: E501
    ):  # fmt: skip
        EmailAddressMother._generate_local_part(min_length=1, max_length=64)


@mark.unit_testing
def test_email_address_mother_of_length_method_happy_path() -> None:
    length = 16

    assert len(EmailAddressMother.of_length(length=length)) == length


@mark.unit_testing
def test_email_address_mother_rfc_create_method_happy_path() -> None:
    value = EmailAddressMother.rfc_create()

    _assert_valid_email(value)
    assert value == value.lower()


@mark.unit_testing
def test_email_address_mother_rfc_create_method_recovers_from_domain_error(monkeypatch: MonkeyPatch) -> None:
    calls = 0

    def domain_factory(cls: type[DomainMother]) -> str:
        nonlocal calls
        calls += 1
        if calls == 1:
            raise KeyError
        return 'example.com'

    monkeypatch.setattr(DomainMother, 'rfc_create', classmethod(domain_factory))

    assert EmailAddressMother.rfc_create().endswith('@example.com')


@mark.unit_testing
def test_email_address_mother_rfc_create_method_fallback(monkeypatch: MonkeyPatch) -> None:
    monkeypatch.setattr(DomainMother, 'rfc_create', classmethod(_oversized_rfc_domain_factory))

    _assert_valid_email(EmailAddressMother.rfc_create())


@mark.unit_testing
def test_email_address_mother_invalid_value_method() -> None:
    assert type(EmailAddressMother.invalid_value()) is str


@mark.unit_testing
def test_email_address_mother_of_length_method_minimum_length_is_valid() -> None:
    for _ in range(100):
        value = EmailAddressMother.of_length(length=7)

        assert len(value) == 7
        assert EmailAddressMother.create(value=value) == value


@mark.unit_testing
def test_email_address_mother_create_method_generated_domain_follows_string_case() -> None:
    for _ in range(100):
        value = EmailAddressMother.create(string_case=StringCase.UPPERCASE)

        assert value == value.upper()


@mark.unit_testing
def test_email_address_mother_create_method_provided_domain_is_unchanged() -> None:
    value = EmailAddressMother.create(domain='example.com', string_case=StringCase.UPPERCASE)

    assert value.endswith('@example.com')


@mark.unit_testing
def test_email_address_mother_create_method_invalid_domain_format() -> None:
    with assert_raises(
        expected_exception=ValueError,
        match='EmailAddressMother domain <<<not a domain>>> has not a valid top level domain.',
    ):
        EmailAddressMother.create(domain='not a domain')
