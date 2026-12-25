"""
Iso3166Alpha3CodeMother module.
"""

from sys import version_info

if version_info >= (3, 12):
    from typing import override  # pragma: no cover
else:
    from typing_extensions import override  # pragma: no cover


from value_object_pattern.usables.identifiers.world import Iso3166Alpha3CodeValueObject

from object_mother_pattern.models import BaseMother
from object_mother_pattern.models._random import choice
from object_mother_pattern.mothers.primitives.string_mother import StringMother

from .utils import get_iso3166_alpha3_codes


class Iso3166Alpha3CodeMother(BaseMother[str]):
    """
    Iso3166Alpha3CodeMother class is responsible for creating valid ISO 3166-1 alpha-3 code values.

    References:
        ISO 3166-1 alpha-3 codes: https://en.wikipedia.org/wiki/List_of_ISO_3166_country_codes

    Example:
    ```python
    from object_mother_pattern.mothers.identifiers.world import Iso3166Alpha3CodeMother

    country_code = Iso3166Alpha3CodeMother.create()
    print(country_code)
    # >>> ESP
    ```
    """

    @classmethod
    @override
    def create(cls, *, value: str | None = None) -> str:
        """
        Create a random valid ISO 3166-1 alpha-3 code. If a specific ISO 3166-1 alpha-3 code value is provided via
        `value`, it is returned after validation. Otherwise, a random valid ISO 3166-1 alpha-3 code is generated.

        Args:
            value (str | None, optional): Specific ISO 3166-1 alpha-3 code value to return. Defaults to None.

        Raises:
            TypeError: If the provided `value` is not a string.
            ValueError: If the provided `value` does not have a valid format.

        Returns:
            str: A valid ISO 3166-1 alpha-3 code.

        Example:
        ```python
        from object_mother_pattern.mothers.identifiers.world import Iso3166Alpha3CodeMother

        country_code = Iso3166Alpha3CodeMother.create()
        print(country_code)
        # >>> ESP
        ```
        """
        if value is not None:
            Iso3166Alpha3CodeValueObject(value=value, title=cls.__name__)

            return value

        return choice(seq=get_iso3166_alpha3_codes())  # noqa: S311

    @classmethod
    def invalid_value(cls) -> str:
        """
        Create an invalid ISO 3166-1 alpha-3 code value.

        Returns:
            str: Invalid ISO 3166-1 alpha-3 code string.

        Example:
        ```python
        from object_mother_pattern.mothers.identifiers.world import Iso3166Alpha3CodeMother

        value = Iso3166Alpha3CodeMother.invalid_value()
        print(value.isprintable())
        # >>> False
        ```
        """
        return StringMother.invalid_value()
