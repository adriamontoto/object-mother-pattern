"""
StringUuidV8Mother module.
"""

from sys import version_info

if version_info >= (3, 12):
    from typing import override  # pragma: no cover
else:
    from typing_extensions import override  # pragma: no cover


from uuid import UUID

from value_object_pattern.usables.identifiers import StringUuidV8ValueObject

from object_mother_pattern.models import BaseMother
from object_mother_pattern.mothers.primitives import StringMother

from .uuid_v8_mother import UuidV8Mother


class StringUuidV8Mother(BaseMother[str]):
    """
    StringUuidV8Mother class is responsible for creating random string UUID8 values.

    Example:
    ```python
    from object_mother_pattern.mothers.identifiers import StringUuidV8Mother

    uuid = StringUuidV8Mother.create()
    print(uuid)
    # >>> 1f6b82d1-1a39-4607-8a28-4dd1453104d3
    ```
    """

    @classmethod
    @override
    def create(cls, *, value: str | None = None) -> str:
        """
        Create a random string UUID value. If a specific string UUID value is provided via `value`, it is returned after
        validation. Otherwise, the method generates a random string UUID.

        Args:
            value (str | None, optional): Specific value to return. Defaults to None.

        Raises:
            TypeError: If the provided `value` is not a string.
            ValueError: If the provided `value` is not a valid UUID string.
            ValueError: If the provided `value` is not a UUID8.

        Returns:
            str: A random string universally unique identifier value.

        Example:
        ```python
        from object_mother_pattern.mothers.identifiers import StringUuidV8Mother

        uuid = StringUuidV8Mother.create()
        print(uuid)
        # >>> 1f6b82d1-1a39-4607-8a28-4dd1453104d3
        ```
        """
        if value is not None:
            StringUuidV8ValueObject(value=value, title=cls.__name__)

            return str(UUID(value))

        return str(UuidV8Mother.create())

    @classmethod
    def invalid_value(cls) -> str:
        """
        Create an invalid string value.

        Returns:
            str: Invalid string.

        Example:
        ```python
        from object_mother_pattern.mothers.identifiers import StringUuidV8Mother

        value = StringUuidV8Mother.invalid_value()
        print(value.isprintable())
        # >>> False
        ```
        """
        return StringMother.invalid_value()
