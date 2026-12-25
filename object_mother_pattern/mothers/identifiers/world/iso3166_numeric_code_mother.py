"""
Iso3166NumericCodeMother module.
"""

from sys import version_info

if version_info >= (3, 12):
    from typing import override  # pragma: no cover
else:
    from typing_extensions import override  # pragma: no cover


from value_object_pattern.usables.identifiers.world import Iso3166NumericCodeValueObject

from object_mother_pattern.models import BaseMother
from object_mother_pattern.models._random import choice

from .utils import get_iso3166_numeric_codes


class Iso3166NumericCodeMother(BaseMother[int]):
    """
    Iso3166NumericCodeMother class is responsible for creating valid ISO 3166-1 numeric code values.

    References:
        ISO 3166-1 numeric codes: https://en.wikipedia.org/wiki/List_of_ISO_3166_country_codes

    Example:
    ```python
    from object_mother_pattern.mothers.identifiers.world import Iso3166NumericCodeMother

    country_code = Iso3166NumericCodeMother.create()
    print(country_code)
    # >>> 724
    ```
    """

    @classmethod
    @override
    def create(cls, *, value: int | None = None) -> int:
        """
        Create a random valid ISO 3166-1 numeric code. If a specific ISO 3166-1 numeric code value is provided via
        `value`, it is returned after validation. Otherwise, a random valid ISO 3166-1 numeric code is generated.

        Args:
            value (int | None, optional): Specific ISO 3166-1 numeric code value to return. Defaults to None.

        Raises:
            TypeError: If the provided `value` is not an integer.
            ValueError: If the provided `value` does not have a valid format.

        Returns:
            int: A valid ISO 3166-1 numeric code.

        Example:
        ```python
        from object_mother_pattern.mothers.identifiers.world import Iso3166NumericCodeMother

        country_code = Iso3166NumericCodeMother.create()
        print(country_code)
        # >>> 724
        ```
        """
        if value is not None:
            Iso3166NumericCodeValueObject(value=value, title=cls.__name__)

            return value

        return choice(seq=get_iso3166_numeric_codes())  # noqa: S311

    @classmethod
    def invalid_value(cls) -> int:
        """
        Create an invalid ISO 3166-1 numeric code value.

        Returns:
            int: Invalid ISO 3166-1 numeric code.

        Example:
        ```python
        from object_mother_pattern.mothers.identifiers.world import Iso3166NumericCodeMother

        value = Iso3166NumericCodeMother.invalid_value()
        print(value)
        # >>> 0
        ```
        """
        return 0
