"""
HttpHttpsUrlMother module.
"""

from sys import version_info

if version_info >= (3, 12):
    from typing import override  # pragma: no cover
else:
    from typing_extensions import override  # pragma: no cover


from value_object_pattern.usables.internet import HttpHttpsUrlValueObject

from object_mother_pattern.models import BaseMother
from object_mother_pattern.models._random import choice
from object_mother_pattern.mothers.primitives.string_mother import StringMother

from .url_mother import UrlMother


class HttpHttpsUrlMother(BaseMother[str]):
    """
    HttpHttpsUrlMother class is responsible for creating random HTTP or HTTPS URL values.

    Example:
    ```python
    from object_mother_pattern.mothers.internet import HttpHttpsUrlMother

    url = HttpHttpsUrlMother.create()
    print(url)
    # >>> https://example.com/orders/list
    ```
    """

    @classmethod
    @override
    def create(cls, *, value: str | None = None, host_type: str | None = None) -> str:
        """
        Create a random HTTP or HTTPS URL value.

        If a specific HTTP or HTTPS URL value is provided via `value`, it is returned after validation. Otherwise,
        a random URL with either the `http` or `https` scheme is generated.

        Args:
            value (str | None, optional): Specific value to return. Defaults to None.
            host_type (str | None, optional): Host type to use. Accepted values are `domain`, `ip`, `ipv4`, and `ipv6`.
                Defaults to None.

        Raises:
            TypeError: If the provided `value` is not a string.
            ValueError: If the provided `value` does not have a valid format.
            TypeError: If `host_type` is not a string.
            ValueError: If `host_type` is not one of `domain`, `ip`, `ipv4`, or `ipv6`.

        Returns:
            str: A randomly generated HTTP or HTTPS URL value.

        Example:
        ```python
        from object_mother_pattern.mothers.internet import HttpHttpsUrlMother

        url = HttpHttpsUrlMother.create()
        print(url)
        # >>> http://api.example.dev/v1/orders
        ```
        """
        if value is not None:
            HttpHttpsUrlValueObject(value=value, title=cls.__name__)

            return value

        return UrlMother.with_scheme(scheme=choice(seq=('http', 'https')), host_type=host_type)  # noqa: S311

    @classmethod
    def invalid_value(cls) -> str:
        """
        Create an invalid HTTP or HTTPS URL value.

        Returns:
            str: Invalid HTTP or HTTPS URL string.

        Example:
        ```python
        from object_mother_pattern.mothers.internet import HttpHttpsUrlMother

        value = HttpHttpsUrlMother.invalid_value()
        print(value.isprintable())
        # >>> False
        ```
        """
        return StringMother.invalid_value()
