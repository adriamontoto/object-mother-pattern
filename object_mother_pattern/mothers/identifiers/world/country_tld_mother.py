"""
CountryTldMother module.
"""

from sys import version_info

if version_info >= (3, 12):
    from typing import override  # pragma: no cover
else:
    from typing_extensions import override  # pragma: no cover


from value_object_pattern.usables.identifiers.world import CountryTldValueObject

from object_mother_pattern.models import BaseMother
from object_mother_pattern.models._random import choice
from object_mother_pattern.mothers.primitives.string_mother import StringMother

from .utils import get_country_tlds


class CountryTldMother(BaseMother[str]):
    """
    CountryTldMother class is responsible for creating valid country top-level domain values.

    References:
        Country code top-level domains: https://en.wikipedia.org/wiki/Country_code_top-level_domain

    Example:
    ```python
    from object_mother_pattern.mothers.identifiers.world import CountryTldMother

    tld = CountryTldMother.create()
    print(tld)
    # >>> .es
    ```
    """

    @classmethod
    @override
    def create(cls, *, value: str | None = None) -> str:
        """
        Create a random valid country top-level domain. If a specific country top-level domain value is provided via
        `value`, it is returned after validation. Otherwise, a random valid country top-level domain is generated.

        Args:
            value (str | None, optional): Specific country top-level domain value to return. Defaults to None.

        Raises:
            TypeError: If the provided `value` is not a string.
            ValueError: If the provided `value` does not have a valid format.

        Returns:
            str: A valid country top-level domain.

        Example:
        ```python
        from object_mother_pattern.mothers.identifiers.world import CountryTldMother

        tld = CountryTldMother.create()
        print(tld)
        # >>> .es
        ```
        """
        if value is not None:
            CountryTldValueObject(value=value, title=cls.__name__)

            return value

        return choice(seq=get_country_tlds())  # noqa: S311

    @classmethod
    def invalid_value(cls) -> str:
        """
        Create an invalid country top-level domain value.

        Returns:
            str: Invalid country top-level domain string.

        Example:
        ```python
        from object_mother_pattern.mothers.identifiers.world import CountryTldMother

        value = CountryTldMother.invalid_value()
        print(value.isprintable())
        # >>> False
        ```
        """
        return StringMother.invalid_value()
