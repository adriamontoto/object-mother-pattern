"""
UsernameMother module.
"""

from sys import version_info

if version_info >= (3, 12):
    from typing import override  # pragma: no cover
else:
    from typing_extensions import override  # pragma: no cover


from string import ascii_lowercase

from value_object_pattern.usables import PositiveIntegerValueObject, StringValueObject

from object_mother_pattern.models import BaseMother
from object_mother_pattern.models._random import choice, randint
from object_mother_pattern.mothers.primitives.string_mother import StringMother

from .utils import get_first_names, get_last_names


class UsernameMother(BaseMother[str]):
    """
    UsernameMother class is responsible for creating random username values.

    Example:
    ```python
    from object_mother_pattern.mothers.people import UsernameMother

    username = UsernameMother.create()
    print(username)
    # >>> rickydavila
    ```
    """

    @classmethod
    @override
    def create(  # noqa: C901
        cls,
        *,
        value: str | None = None,
        min_length: int = 3,
        max_length: int = 32,
        separators: str = '_',
    ) -> str:
        """
        Create a random string username value. If a specific string username value is provided via `value`, it is
        returned after validation. Otherwise, a random string username value is generated within the provided range of
        `min_length` and `max_length` (both included), additionally can use `separators` to add some characters between
        the words. All alphanumeric characters are allowed + the provided `separators`.

        Args:
            value (str | None, optional): Specific value to return. Defaults to None.
            min_length (int, optional): Minimum length of the username. Must be >= 1. Defaults to 3.
            max_length (int, optional): Maximum length of the username. Must be >= 1 and >= `min_length`. Defaults to
            32.
            separators (str, optional): Separator characters to use in the username. Defaults to '._-'.

        Raises:
            TypeError: If the provided `value` is not a string.
            TypeError: If `min_length` is not an integer.
            TypeError: If `max_length` is not an integer.
            TypeError: If `separators` is not a string.
            ValueError: If `min_length` is not greater than 0.
            ValueError: If `max_length` is not greater than 0.
            ValueError: If `min_length` is greater than `max_length`.

        Returns:
            str: A randomly generated username value in the provided range.

        Example:
        ```python
        from object_mother_pattern.mothers.people import UsernameMother

        username = UsernameMother.create()
        print(username)
        # >>> rickydavila
        ```
        """
        if value is not None:
            StringValueObject(value=value, title=cls.__name__)

            return value

        PositiveIntegerValueObject(value=min_length, title=cls.__name__, parameter='min_length')

        PositiveIntegerValueObject(value=max_length, title=cls.__name__, parameter='max_length')

        StringValueObject(value=separators, title=cls.__name__, parameter='separators')

        if min_length > max_length:
            raise ValueError(f'{cls.__name__} min_length <<<{min_length}>>> must be lower than or equal to max_length <<<{max_length}>>>.')  # noqa: E501  # fmt: skip

        length = randint(a=min_length, b=max_length)  # noqa: S311

        username = cls._username()
        while len(username) < length:
            separator = choice(seq=separators) if separators else ''  # noqa: S311  # pragma: no cover
            username += separator + cls._username()  # pragma: no cover

        username = username[:length]
        if username[-1] in separators:
            username = username[:-1] + choice(seq=ascii_lowercase)  # noqa: S311  # pragma: no cover

        return username

    @classmethod
    def _username(cls) -> str:
        """
        Create a random username from a first name and a last name.

        Returns:
            str: Lowercase alphanumeric username, such as `rickydavila`, `rdavila` or `ricky42`.
        """
        first_name = choice(seq=get_first_names()).lower()  # noqa: S311
        last_name = choice(seq=get_last_names()).lower()  # noqa: S311
        number = randint(a=10, b=99)  # noqa: S311

        return choice(seq=(f'{first_name}{last_name}', f'{first_name[0]}{last_name}', f'{first_name}{number}'))  # noqa: S311

    @classmethod
    def of_length(cls, *, length: int) -> str:
        """
        Create a random string username value of a specific `length`. All alphanumeric characters are allowed + the
        provided `separators`.

        Args:
            length (int): Length of the username. Must be >= 1.

        Raises:
            TypeError: If `length` is not an integer.
            ValueError: If `length` is not greater than 0.

        Returns:
            str: A randomly generated username value of the provided length.

        Example:
        ```python
        from object_mother_pattern.mothers.people import UsernameMother

        username = UsernameMother.of_length(length=5)
        print(username)
        # >>> mvill
        ```
        """
        return cls.create(min_length=length, max_length=length)

    @classmethod
    def invalid_value(cls) -> str:
        """
        Create an invalid string username value.

        Returns:
            str: Invalid string username string.

        Example:
        ```python
        from object_mother_pattern.mothers.people import UsernameMother

        value = UsernameMother.invalid_value()
        print(value.isprintable())
        # >>> False
        ```
        """
        return StringMother.invalid_value()
