"""
KebabCaseKeyMother module.
"""

from sys import version_info

if version_info >= (3, 12):
    from typing import override  # pragma: no cover
else:
    from typing_extensions import override  # pragma: no cover


from object_mother_pattern.models import BaseMother
from object_mother_pattern.mothers.primitives.string_mother import StringMother

from .key_mother import KeyMother


class KebabCaseKeyMother(BaseMother[str]):
    """
    KebabCaseKeyMother class is responsible for creating random kebab-case dotted key values.

    Example:
    ```python
    from object_mother_pattern.mothers.internet import KebabCaseKeyMother

    key = KebabCaseKeyMother.create()
    print(key)
    # >>> account.api-keys.rotate-after-days
    ```
    """

    @classmethod
    @override
    def create(cls, *, value: str | None = None, min_length: int = 1, max_length: int = 64) -> str:
        """
        Create a random kebab-case dotted key value. If a specific key value is provided via `value`, it is returned
        after validation.

        Args:
            value (str | None, optional): Specific value to return. Defaults to None.
            min_length (int, optional): Minimum length of the key. Must be >= 1. Defaults to 1.
            max_length (int, optional): Maximum length of the key. Must be >= 1 and >= `min_length`. Defaults to 64.

        Raises:
            TypeError: If the provided `value` is not a string.
            TypeError: If `min_length` is not an integer.
            TypeError: If `max_length` is not an integer.
            ValueError: If `min_length` is less than 1.
            ValueError: If `max_length` is less than 1.
            ValueError: If `min_length` is greater than `max_length`.

        Returns:
            str: A random kebab-case dotted key value.

        Example:
        ```python
        from object_mother_pattern.mothers.internet import KebabCaseKeyMother

        key = KebabCaseKeyMother.create()
        print(key)
        # >>> account.api-keys.rotate-after-days
        ```
        """
        if value is not None:
            if type(value) is not str:
                raise TypeError('KebabCaseKeyMother value must be a string.')

            return value

        if type(min_length) is not int:
            raise TypeError('KebabCaseKeyMother min_length must be an integer.')

        if type(max_length) is not int:
            raise TypeError('KebabCaseKeyMother max_length must be an integer.')

        if min_length < 1:
            raise ValueError('KebabCaseKeyMother min_length must be greater than or equal to 1.')

        if max_length < 1:
            raise ValueError('KebabCaseKeyMother max_length must be greater than or equal to 1.')

        if min_length > max_length:
            raise ValueError('KebabCaseKeyMother min_length must be less than or equal to max_length.')

        return KeyMother.kebab_case(min_length=min_length, max_length=max_length)

    @classmethod
    def of_length(cls, *, length: int) -> str:
        """
        Create a random kebab-case dotted key value of a specific `length`.

        Args:
            length (int): Length of the key. Must be >= 1.

        Returns:
            str: A random kebab-case dotted key value with the provided length.

        Example:
        ```python
        from object_mother_pattern.mothers.internet import KebabCaseKeyMother

        key = KebabCaseKeyMother.of_length(length=16)
        print(key)
        # >>> account.api-keys
        ```
        """
        return cls.create(min_length=length, max_length=length)

    @classmethod
    def invalid_value(cls) -> str:
        """
        Create an invalid kebab-case dotted key value.

        Returns:
            str: Invalid kebab-case dotted key string.
        """
        return StringMother.invalid_value()
