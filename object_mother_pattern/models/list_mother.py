"""
Object mother for list values.
"""

from sys import version_info

if version_info >= (3, 12):
    from typing import override  # pragma: no cover
else:
    from typing_extensions import override  # pragma: no cover


from collections.abc import Callable
from typing import Any, TypeVar, cast

from value_object_pattern.models.collections import ListValueObject
from value_object_pattern.usables import PositiveOrZeroIntegerValueObject

from ._random import randint
from .base_mother import BaseMother

T = TypeVar('T')


class _ListValueObject(ListValueObject[Any]):
    """
    Ensure the provided value is a list.
    """


class ListMother(BaseMother[list[T]]):
    """
    Generate lists with optional length bounds and item factories.

    `ListMother` can validate and return an explicit list, create a list of `None` placeholders, or call an
    `item_mother` once per generated item. Use `of_length()` when a test needs an exact size.

    Example:
    ```python
    from object_mother_pattern.models import ListMother
    from object_mother_pattern.mothers import IntegerMother

    values = ListMother.create(min_length=2, max_length=5, item_mother=IntegerMother.create)
    print(values)
    # >>> [13, -42, 8]
    ```
    """

    @classmethod
    @override
    def create(
        cls,
        *,
        value: list[T] | None = None,
        min_length: int = 0,
        max_length: int = 10,
        item_mother: Callable[[], T] | None = None,
    ) -> list[T]:
        """
        Create a list value.

        If `value` is provided, it is validated and returned. Otherwise, a random list length is selected between
        `min_length` and `max_length`. When `item_mother` is provided, it is called once for every item; without it, the
        list is filled with `None` placeholders.

        Args:
            value (list[T] | None, optional): Specific list value to return. Defaults to None.
            min_length (int, optional): Minimum length of the list. Must be >= 0. Defaults to 0.
            max_length (int, optional): Maximum length of the list. Must be >= 0 and >= `min_length`. Defaults to 10.
            item_mother (Callable[[], T] | None, optional): Mother callable used to create each item. Defaults to None.

        Raises:
            TypeError: If the provided `value` is not a list.
            TypeError: If `min_length` is not an integer.
            TypeError: If `max_length` is not an integer.
            ValueError: If `min_length` is less than 0.
            ValueError: If `max_length` is less than 0.
            ValueError: If `min_length` is greater than `max_length`.
            TypeError: If `item_mother` is not callable.

        Returns:
            list[T]: Random list value of length between `min_length` and `max_length`.

        Example:
        ```python
        from object_mother_pattern.models import ListMother
        from object_mother_pattern.mothers import StringMother

        values = ListMother.create(min_length=2, max_length=4, item_mother=StringMother.create)
        print(values)
        # >>> ['alpha', 'beta', 'gamma']
        ```
        """
        if value is not None:
            _ListValueObject(value=value, title=cls.__name__)

            return value

        PositiveOrZeroIntegerValueObject(value=min_length, title=cls.__name__, parameter='min_length')

        PositiveOrZeroIntegerValueObject(value=max_length, title=cls.__name__, parameter='max_length')

        if min_length > max_length:
            raise ValueError(f'{cls.__name__} min_length <<<{min_length}>>> must be lower than or equal to max_length <<<{max_length}>>>.')  # noqa: E501  # fmt: skip

        if item_mother is not None and not callable(item_mother):
            raise TypeError(f'{cls.__name__} item_mother <<<{item_mother}>>> must be callable. Got <<<{type(item_mother).__name__}>>> type.')  # noqa: E501  # fmt: skip

        length = randint(a=min_length, b=max_length)  # noqa: S311
        if item_mother is None:
            return cast('list[T]', [None for _ in range(length)])

        return [item_mother() for _ in range(length)]

    @classmethod
    def empty(cls) -> list[Any]:
        """
        Create an empty list value.

        Returns:
            list[Any]: Empty list.

        Example:
        ```python
        from object_mother_pattern.models import ListMother

        values = ListMother.empty()
        print(values)
        # >>> []
        ```
        """
        return []

    @classmethod
    def of_length(cls, *, length: int, item_mother: Callable[[], T] | None = None) -> list[T]:
        """
        Create a list with exactly `length` items.

        Args:
            length (int): Exact length of the list. Must be >= 0.
            item_mother (Callable[[], T] | None, optional): Mother callable used to create each item. Defaults to None.

        Raises:
            TypeError: If `length` is not an integer.
            ValueError: If `length` is less than 0.
            TypeError: If `item_mother` is not callable.

        Returns:
            list[T]: Random list value with exactly `length` items.

        Example:
        ```python
        from object_mother_pattern.models import ListMother
        from object_mother_pattern.mothers import IntegerMother

        values = ListMother.of_length(length=3, item_mother=IntegerMother.create)
        print(values)
        # >>> [7, -1, 42]
        ```
        """
        return cls.create(min_length=length, max_length=length, item_mother=item_mother)
