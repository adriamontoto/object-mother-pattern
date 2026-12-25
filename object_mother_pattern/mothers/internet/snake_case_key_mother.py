"""
SnakeCaseKeyMother module.
"""

from sys import version_info

if version_info >= (3, 12):
    from typing import override  # pragma: no cover
else:
    from typing_extensions import override  # pragma: no cover


from value_object_pattern.usables import PositiveIntegerValueObject
from value_object_pattern.usables.internet import SnakeCaseKeyValueObject

from object_mother_pattern.models import BaseMother
from object_mother_pattern.mothers.primitives.string_mother import StringMother

from .key_mother import KeyMother


class SnakeCaseKeyMother(BaseMother[str]):
    """
    SnakeCaseKeyMother class is responsible for creating random snake_case dotted key values.

    Example:
    ```python
    from object_mother_pattern.mothers.internet import SnakeCaseKeyMother

    key = SnakeCaseKeyMother.create()
    print(key)
    # >>> account.api_keys.rotate_after_days
    ```
    """

    @classmethod
    @override
    def create(cls, *, value: str | None = None, min_length: int = 1, max_length: int = 64) -> str:
        """
        Create a random snake_case dotted key value. If a specific key value is provided via `value`, it is returned
        after validation.

        Args:
            value (str | None, optional): Specific value to return. Defaults to None.
            min_length (int, optional): Minimum length of the key. Must be >= 1. Defaults to 1.
            max_length (int, optional): Maximum length of the key. Must be >= 1 and >= `min_length`. Defaults to 64.

        Raises:
            TypeError: If the provided `value` is not a string.
            ValueError: If the provided `value` does not have a valid format.
            TypeError: If `min_length` is not an integer.
            TypeError: If `max_length` is not an integer.
            ValueError: If `min_length` is less than 1.
            ValueError: If `max_length` is less than 1.
            ValueError: If `min_length` is greater than `max_length`.

        Returns:
            str: A random snake_case dotted key value.

        Example:
        ```python
        from object_mother_pattern.mothers.internet import SnakeCaseKeyMother

        key = SnakeCaseKeyMother.create()
        print(key)
        # >>> account.api_keys.rotate_after_days
        ```
        """
        if value is not None:
            SnakeCaseKeyValueObject(value=value, title=cls.__name__)

            return value

        PositiveIntegerValueObject(value=min_length, title=cls.__name__, parameter='min_length')

        PositiveIntegerValueObject(value=max_length, title=cls.__name__, parameter='max_length')

        if min_length > max_length:
            raise ValueError(f'{cls.__name__} min_length <<<{min_length}>>> must be lower than or equal to max_length <<<{max_length}>>>.')  # noqa: E501  # fmt: skip

        return KeyMother.snake_case(min_length=min_length, max_length=max_length)

    @classmethod
    def of_length(cls, *, length: int) -> str:
        """
        Create a random snake_case dotted key value of a specific `length`.

        Args:
            length (int): Length of the key. Must be >= 1.

        Raises:
            TypeError: If `length` is not an integer.
            ValueError: If `length` is less than 1.

        Returns:
            str: A random snake_case dotted key value with the provided length.

        Example:
        ```python
        from object_mother_pattern.mothers.internet import SnakeCaseKeyMother

        key = SnakeCaseKeyMother.of_length(length=16)
        print(key)
        # >>> account.api_keys
        ```
        """
        return cls.create(min_length=length, max_length=length)

    @classmethod
    def invalid_value(cls) -> str:
        """
        Create an invalid snake_case dotted key value.

        Returns:
            str: Invalid snake_case dotted key string.

        Example:
        ```python
        from object_mother_pattern.mothers.internet import SnakeCaseKeyMother

        value = SnakeCaseKeyMother.invalid_value()
        print(value.isprintable())
        # >>> False
        ```
        """
        return StringMother.invalid_value()
