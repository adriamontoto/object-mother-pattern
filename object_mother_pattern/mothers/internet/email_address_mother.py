"""
EmailAddressMother module.
"""

from sys import version_info

if version_info >= (3, 12):
    from typing import override  # pragma: no cover
else:
    from typing_extensions import override  # pragma: no cover


from typing import assert_never

from value_object_pattern.usables import IntegerValueObject
from value_object_pattern.usables.internet import DomainValueObject, EmailAddressValueObject

from object_mother_pattern.models import BaseMother
from object_mother_pattern.models._random import choice
from object_mother_pattern.mothers import StringCase, StringMother
from object_mother_pattern.mothers._string_case_value_object import StringCaseValueObject
from object_mother_pattern.mothers.people import UsernameMother

from .domain_mother import DomainMother


class EmailAddressMother(BaseMother[str]):
    """
    EmailAddressMother class is responsible for creating random email address values.

    Example:
    ```python
    from object_mother_pattern.mothers.internet import EmailAddressMother

    email_address = EmailAddressMother.create()
    print(email_address)
    # >>> fowler.archer.com
    ```
    """

    _type: type = str

    @classmethod
    @override
    def create(  # noqa: C901
        cls,
        *,
        value: str | None = None,
        min_length: int = 8,
        max_length: int = 64,
        domain: str | None = None,
        string_case: StringCase | str | None = None,
    ) -> str:
        """
        Create a random email address value. If a specific email address value is provided via `value`, it is returned
        after validation. Otherwise, a random email address value is generated within the provided range of `min_length`
        and `max_length` (both included) and with the provided `domain`. If `domain` is None, a random domain is
        generated. If `string_case` is None, a random case is chosen from the available StringCase options.

        Args:
            value (str | None, optional): Specific value to return. Defaults to None.
            min_length (int, optional): The minimum length of the email address. Must be >= 7. Defaults to 8.
            max_length (int, optional): The maximum length of the email address. Must be <= 254 and >= `min_length`.
            Defaults to 64.
            domain (str | None, optional): The domain of the email address. It is used unchanged. Defaults to None.
            string_case (StringCase | str | None, optional): The case of the email address, except for a provided
            `domain`. Defaults to None.

        Raises:
            TypeError: If the provided `value` is not a string.
            ValueError: If the provided `value` does not have a valid format.
            TypeError: If `min_length` is not an integer.
            TypeError: If `max_length` is not an integer.
            ValueError: If `min_length` is less than 7.
            ValueError: If `max_length` is more than 254.
            ValueError: If `min_length` is greater than `max_length`.
            TypeError: If `string_case` is not a StringCase or its string value.
            TypeError: If `domain` is not a string.
            ValueError: If `domain` is not a valid domain.
            ValueError: If `domain` does not fit between `min_length` and `max_length`.

        Returns:
            str: A randomly generated email address value with the provided constraints.

        Example:
        ```python
        from object_mother_pattern.mothers.internet import EmailAddressMother

        email = EmailAddressMother.create()
        print(email)
        # >>> TAPIAERICA.TRACIEENGLISH.MODONNELL@VALI9ITY.DEMOCRAT
        ```
        """
        if value is not None:
            EmailAddressValueObject(value=value, title=cls.__name__)

            return value

        IntegerValueObject(value=min_length, title=cls.__name__, parameter='min_length')

        IntegerValueObject(value=max_length, title=cls.__name__, parameter='max_length')

        if min_length < 7:
            raise ValueError(f'{cls.__name__} min_length <<<{min_length}>>> must be greater than or equal to <<<7>>>.')

        if max_length > 254:
            raise ValueError(f'{cls.__name__} max_length <<<{max_length}>>> must be lower than or equal to <<<254>>>.')

        if min_length > max_length:
            raise ValueError(f'{cls.__name__} min_length <<<{min_length}>>> must be lower than or equal to max_length <<<{max_length}>>>.')  # noqa: E501  # fmt: skip

        if string_case is None:
            string_case = StringCase(value=choice(seq=tuple(StringCase)))  # noqa: S311

        string_case = StringCaseValueObject(value=string_case, title=cls.__name__, parameter='string_case').value

        domain_provided = domain is not None
        if domain is not None:
            DomainValueObject(value=domain, title=cls.__name__, parameter='domain')

        local_part = None
        final_domain = None

        for _ in range(1000):
            try:
                current_domain = DomainMother.create() if domain is None else domain

                domain_len = len(current_domain)
                at_sign_len = 1
                max_local = min(max_length - domain_len - at_sign_len, 64)
                min_local = max(min_length - domain_len - at_sign_len, 1)

                if min_local > max_local:
                    if domain_provided:
                        raise ValueError(f'{cls.__name__} domain <<<{current_domain}>>> does not fit in an email address with length between <<<{min_length}>>> and <<<{max_length}>>>.')  # noqa: E501  # fmt: skip

                    continue

                local_part = cls._generate_local_part(min_length=min_local, max_length=max_local)
                final_domain = current_domain
                break

            except ValueError as exception:
                if domain_provided:
                    raise exception

                continue

        if local_part is None or final_domain is None:
            at_sign_len = 1

            if min_length == max_length:
                final_domain = 'a.co' if max_length <= 10 else 'ex.co'

                local_len = max_length - len(final_domain) - at_sign_len

                if local_len <= 64:
                    local_part = 'x' * local_len
                else:
                    local_part = 'x' * 64
                    needed_domain_len = max_length - 64 - at_sign_len
                    if needed_domain_len <= 10:
                        final_domain = f'{"x" * (needed_domain_len - 3)}.co'
                    else:
                        parts = []
                        remaining = needed_domain_len - 3
                        while remaining > 0:
                            part_len = min(remaining, 10)
                            parts.append('x' * part_len)
                            remaining -= part_len
                            if remaining > 0:
                                remaining -= 1
                        parts.append('co')
                        final_domain = '.'.join(parts)
            else:
                final_domain = 'ex.co'
                local_len = min(max_length - len(final_domain) - at_sign_len, 64)
                local_len = max(min_length - len(final_domain) - at_sign_len, local_len)
                local_len = max(1, local_len)
                local_part = UsernameMother.create(min_length=local_len, max_length=local_len, separators='.')

        local_part = cls._apply_case(value=local_part, string_case=string_case)
        if not domain_provided:
            final_domain = cls._apply_case(value=final_domain, string_case=string_case)

        return f'{local_part}@{final_domain}'

    @classmethod
    def _apply_case(cls, *, value: str, string_case: StringCase) -> str:
        """
        Apply a string case to a part of the email address.

        Args:
            value (str): Part of the email address.
            string_case (StringCase): Case to apply.

        Returns:
            str: The part with the requested case.
        """
        match string_case:
            case StringCase.LOWERCASE:
                return value.lower()

            case StringCase.UPPERCASE:
                return value.upper()

            case StringCase.MIXEDCASE:
                return ''.join(choice(seq=(char.upper(), char.lower())) for char in value)  # noqa: S311

            case _:  # pragma: no cover
                assert_never(string_case)

    @classmethod
    def _generate_local_part(cls, *, min_length: int, max_length: int) -> str:
        """
        Generate a random local part for an email address.

        Args:
            min_length (int): Minimum length of the local part.
            max_length (int): Maximum length of the local part.

        Raises:
            ValueError: If the generated local part has more than 64 characters.

        Returns:
            str: Random local part.
        """
        local_part = UsernameMother.create(min_length=min_length, max_length=max_length, separators='.')
        if len(local_part) > 64:
            raise ValueError(f'{cls.__name__} local_part <<<{local_part}>>> is too long. Maximum length is <<<64>>>. Got length <<<{len(local_part)}>>>.')  # noqa: E501  # fmt: skip

        return local_part

    @classmethod
    def of_length(cls, *, length: int) -> str:
        """
        Create a random email address value of a specific length.

        Args:
            length (int): Required total email-address length. Must be >= 7 and <= 254.

        Raises:
            TypeError: If `length` is not an integer.
            ValueError: If `length` is less than 7.
            ValueError: If `length` is more than 254.

        Returns:
            str: Generated email address with exactly `length` characters.

        Example:
        ```python
        from object_mother_pattern.mothers.internet import EmailAddressMother

        email = EmailAddressMother.of_length(length=20)
        print(email)
        # >>> LBE@C--2ST1-A.C.S.BW
        ```
        """
        return cls.create(min_length=length, max_length=length)

    @classmethod
    def rfc_create(cls) -> str:
        """
        Create a random syntactically valid email address value based on RFC length constraints.

        The generated value keeps the local part within 64 characters and the complete address within 254 characters.

        Returns:
            str: RFC-length-compatible email address value.

        Example:
        ```python
        from object_mother_pattern.mothers.internet import EmailAddressMother

        email = EmailAddressMother.rfc_create()
        print(email)
        # >>> ann56.ricehectorb@u.eden.sir.kpmg
        ```
        """
        for _ in range(1000):
            try:
                domain = DomainMother.rfc_create()

                domain_len = len(domain)
                at_sign_len = 1
                max_local = min(254 - domain_len - at_sign_len, 64)
                min_local = max(7 - domain_len - at_sign_len, 1)

                if min_local > max_local:
                    continue

                local_part = cls._generate_local_part(min_length=min_local, max_length=max_local)

                return f'{local_part.lower()}@{domain}'

            except (ValueError, KeyError):
                continue

        return cls.create(min_length=7, max_length=254, string_case=StringCase.LOWERCASE)

    @classmethod
    def invalid_value(cls) -> str:
        """
        Create an invalid email address value for negative-path tests.

        Returns:
            str: Invalid email-address value.

        Example:
        ```python
        from object_mother_pattern.mothers.internet import EmailAddressMother

        value = EmailAddressMother.invalid_value()
        print(value.isprintable())
        # >>> False
        ```
        """
        return StringMother.invalid_value()
