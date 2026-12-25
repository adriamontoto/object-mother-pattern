"""
Ipv6NetworkMother module.
"""

from sys import version_info

if version_info >= (3, 12):
    from typing import override  # pragma: no cover
else:
    from typing_extensions import override  # pragma: no cover


from ipaddress import IPv6Network

from value_object_pattern.usables.internet import Ipv6NetworkValueObject

from object_mother_pattern.models import BaseMother
from object_mother_pattern.models._random import getrandbits, randint
from object_mother_pattern.mothers.primitives.string_mother import StringMother


class Ipv6NetworkMother(BaseMother[str]):
    """
    Ipv6NetworkMother class is responsible for creating random IPv6 network values.

    Example:
    ```python
    from object_mother_pattern.mothers.internet import Ipv6NetworkMother

    network = Ipv6NetworkMother.create()
    print(network)
    # >>> bc70:4687:255a:44f6:b000::/68
    ```
    """

    @classmethod
    @override
    def create(cls, *, value: str | None = None) -> str:
        """
        Create a random IPv6 network value. If a specific IPv6 network value is provided via `value`, it is returned
        after validation. Otherwise, a random IPv6 network value is generated.

        Args:
            value (str | None, optional): Specific value to return. Defaults to None.

        Raises:
            TypeError: If the provided `value` is not a string.
            ValueError: If the provided `value` does not have a valid format.

        Returns:
            str: A randomly generated IPv6 network value.

        Example:
        ```python
        from object_mother_pattern.mothers.internet import Ipv6NetworkMother

        network = Ipv6NetworkMother.create()
        print(network)
        # >>> bc70:4687:255a:44f6:b000::/68
        ```
        """
        if value is not None:
            Ipv6NetworkValueObject(value=value, title=cls.__name__)

            return value

        return str(IPv6Network(address=(getrandbits(128), randint(a=0, b=128)), strict=False))  # noqa: S311

    @classmethod
    def invalid_value(cls) -> str:
        """
        Create an invalid IPv6 network value.

        Returns:
            str: Invalid IPv6 network string.

        Example:
        ```python
        from object_mother_pattern.mothers.internet import Ipv6NetworkMother

        value = Ipv6NetworkMother.invalid_value()
        print(value.isprintable())
        # >>> False
        ```
        """
        return StringMother.invalid_value()
