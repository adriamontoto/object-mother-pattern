from re import escape
from typing import Any

from pytest import MonkeyPatch, mark, raises as assert_raises

from object_mother_pattern.mothers import IntegerMother, StringCase, StringMother
from object_mother_pattern.mothers.internet import DomainMother, EmailAddressMother
from object_mother_pattern.mothers.people import UsernameMother


def _domain_factory_that_fails_after_first_call() -> Any:
    def factory(cls: type[DomainMother], /, **kwargs: object) -> str:
        if 'string_case' in kwargs:
            return 'example.com'

        raise ValueError

    return classmethod(factory)


def _domain_factory_that_returns_one_oversized_domain() -> Any:
    calls = 0

    def factory(cls: type[DomainMother], /, **kwargs: object) -> str:
        nonlocal calls
        if 'string_case' in kwargs:
            return 'example.com'

        calls += 1
        if calls == 1:
            return 'x' * 254

        return 'example.com'

    return classmethod(factory)


def _long_username_factory(cls: type[UsernameMother], /, **kwargs: object) -> str:
    return 'x' * 65


def _oversized_rfc_domain_factory(cls: type[DomainMother]) -> str:
    return 'x' * 254


def _assert_valid_email(value: str, *, min_length: int = 6, max_length: int = 254) -> None:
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
    with assert_raises(
        expected_exception=TypeError,
        match='EmailAddressMother value must be a string.',
    ):
        EmailAddressMother.create(value=EmailAddressMother.invalid_type())


@mark.unit_testing
def test_email_address_mother_create_method_invalid_min_length_type() -> None:
    with assert_raises(
        expected_exception=TypeError,
        match='EmailAddressMother min_length must be an integer.',
    ):
        EmailAddressMother.create(min_length=IntegerMother.invalid_type())


@mark.unit_testing
def test_email_address_mother_create_method_invalid_max_length_type() -> None:
    with assert_raises(
        expected_exception=TypeError,
        match='EmailAddressMother max_length must be an integer.',
    ):
        EmailAddressMother.create(max_length=IntegerMother.invalid_type())


@mark.unit_testing
def test_email_address_mother_create_method_min_length_too_small() -> None:
    with assert_raises(
        expected_exception=ValueError,
        match='EmailAddressMother min_length must be at least 6.',
    ):
        EmailAddressMother.create(min_length=5)


@mark.unit_testing
def test_email_address_mother_create_method_max_length_too_large() -> None:
    with assert_raises(
        expected_exception=ValueError,
        match='EmailAddressMother max_length must be at most 254.',
    ):
        EmailAddressMother.create(max_length=255)


@mark.unit_testing
def test_email_address_mother_create_method_min_length_greater_than_max_length() -> None:
    with assert_raises(
        expected_exception=ValueError,
        match='EmailAddressMother min_length must be less than or equal to max_length.',
    ):
        EmailAddressMother.create(min_length=20, max_length=10)


@mark.unit_testing
def test_email_address_mother_create_method_with_domain() -> None:
    value = EmailAddressMother.create(domain='example.com', string_case=StringCase.LOWERCASE)

    assert value.endswith('@example.com')
    assert value.split('@')[0].islower()


@mark.unit_testing
def test_email_address_mother_create_method_invalid_domain_type() -> None:
    with assert_raises(
        expected_exception=TypeError,
        match='EmailAddressMother domain must be a string.',
    ):
        EmailAddressMother.create(domain=EmailAddressMother.invalid_type())


@mark.unit_testing
def test_email_address_mother_create_method_domain_too_long() -> None:
    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern='Domain "example.com" is too long to satisfy min_length 8.'),
    ):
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
    with assert_raises(
        expected_exception=TypeError,
        match='EmailAddressMother string_case must be a StringCase.',
    ):
        EmailAddressMother.create(string_case=StringMother.invalid_type())


@mark.unit_testing
def test_email_address_mother_create_method_fallback_exact_short_length(monkeypatch: MonkeyPatch) -> None:
    monkeypatch.setattr(DomainMother, 'create', _domain_factory_that_fails_after_first_call())

    assert EmailAddressMother.create(min_length=6, max_length=6, string_case=StringCase.LOWERCASE) == 'xx@a.b'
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
    monkeypatch.setattr(DomainMother, 'create', _domain_factory_that_fails_after_first_call())

    assert len(EmailAddressMother.create(min_length=75, max_length=75, string_case=StringCase.LOWERCASE)) == 75
    assert len(EmailAddressMother.create(min_length=100, max_length=100, string_case=StringCase.LOWERCASE)) == 100


@mark.unit_testing
def test_email_address_mother_create_method_fallback_range(monkeypatch: MonkeyPatch) -> None:
    monkeypatch.setattr(DomainMother, 'create', _domain_factory_that_fails_after_first_call())

    _assert_valid_email(
        EmailAddressMother.create(min_length=6, max_length=7, string_case=StringCase.LOWERCASE),
        min_length=6,
        max_length=7,
    )


@mark.unit_testing
def test_email_address_mother_generate_local_part_method_rejects_long_values(monkeypatch: MonkeyPatch) -> None:
    monkeypatch.setattr(UsernameMother, 'create', classmethod(_long_username_factory))

    with assert_raises(
        expected_exception=ValueError,
        match='Local part length must be less than or equal to 64.',
    ):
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
