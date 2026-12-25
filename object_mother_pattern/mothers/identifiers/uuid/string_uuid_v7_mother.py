"""
StringUuidV7Mother module.
"""

from sys import version_info

if version_info >= (3, 12):
    from typing import override  # pragma: no cover
else:
    from typing_extensions import override  # pragma: no cover


from uuid import UUID

from value_object_pattern.usables.identifiers import StringUuidV7ValueObject

from object_mother_pattern.models import BaseMother
from object_mother_pattern.mothers.primitives import StringMother

from .uuid_v7_mother import UuidV7Mother


class StringUuidV7Mother(BaseMother[str]):
    """
    StringUuidV7Mother class is responsible for creating random string UUID7 values.

    Example:
    ```python
    from object_mother_pattern.mothers.identifiers import StringUuidV7Mother

    uuid = StringUuidV7Mother.create()
    print(uuid)
    # >>> 019afedd-025c-7f00-b22f-796d93c9b9cb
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
            ValueError: If the provided `value` is not a UUID7.

        Returns:
            str: A random string universally unique identifier value.

        Example:
        ```python
        from object_mother_pattern.mothers.identifiers import StringUuidV7Mother

        uuid = StringUuidV7Mother.create()
        print(uuid)
        # >>> 019afedd-025c-7f00-b22f-796d93c9b9cb
        ```
        """
        if value is not None:
            StringUuidV7ValueObject(value=value, title=cls.__name__)

            return str(UUID(value))

        return str(UuidV7Mother.create())

    @classmethod
    def invalid_value(cls) -> str:
        """
        Create an invalid string value.

        Returns:
            str: Invalid string.

        Example:
        ```python
        from object_mother_pattern.mothers.identifiers import StringUuidV7Mother

        value = StringUuidV7Mother.invalid_value()
        print(value.isprintable())
        # >>> False
        ```
        """
        return StringMother.invalid_value()
