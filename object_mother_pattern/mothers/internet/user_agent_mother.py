"""
UserAgentMother module.
"""

from sys import version_info

if version_info >= (3, 12):
    from typing import override  # pragma: no cover
else:
    from typing_extensions import override  # pragma: no cover


from string import ascii_lowercase

from value_object_pattern.usables import PositiveIntegerValueObject
from value_object_pattern.usables.internet import UserAgentValueObject

from object_mother_pattern.models import BaseMother
from object_mother_pattern.models._random import choice, randint
from object_mother_pattern.mothers.primitives.string_mother import StringMother

from .utils._user_agents import create_browser_user_agent


class UserAgentMother(BaseMother[str]):
    """
    UserAgentMother class is responsible for creating random user agent values of current desktop, Android and iOS
    browsers.

    Example:
    ```python
    from object_mother_pattern.mothers.internet import UserAgentMother

    agent = UserAgentMother.create()
    print(agent)
    # >>> Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/134.0.0.0 Safari/537.36
    ```
    """

    @classmethod
    @override
    def create(cls, *, value: str | None = None, min_length: int = 64, max_length: int = 256) -> str:
        """
        Create a random user agent value. If a specific user agent value is provided via `value`, it is returned after
        validation. Otherwise, a random user agent value is generated within the provided range of `min_length` and
        `max_length` (both included).

        The value is a complete user agent when its length is in the range, which is always true for the default range.
        Otherwise, it is repeated and cut to a length in the range.

        Args:
            value (str | None, optional): Specific value to return. Defaults to None.
            min_length (int, optional): Minimum length of the user agent. Must be >= 1. Defaults to 64.
            max_length (int, optional): Maximum length of the user agent. Must be >= 1 and >= `min_length`. Defaults to
            256.

        Raises:
            TypeError: If the provided `value` is not a string.
            ValueError: If the provided `value` does not have a valid format.
            TypeError: If `min_length` is not an integer.
            TypeError: If `max_length` is not an integer.
            ValueError: If `min_length` is not greater than 0.
            ValueError: If `max_length` is not greater than 0.
            ValueError: If `min_length` is greater than `max_length`.

        Returns:
            str: A randomly generated user agent value in the provided range.

        Example:
        ```python
        from object_mother_pattern.mothers.internet import UserAgentMother

        agent = UserAgentMother.create()
        print(agent)
        # >>> Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/134.0.0.0 Safari/537.36
        ```
        """
        if value is not None:
            UserAgentValueObject(value=value, title=cls.__name__)

            return value

        PositiveIntegerValueObject(value=min_length, title=cls.__name__, parameter='min_length')

        PositiveIntegerValueObject(value=max_length, title=cls.__name__, parameter='max_length')

        if min_length > max_length:
            raise ValueError(f'{cls.__name__} min_length <<<{min_length}>>> must be lower than or equal to max_length <<<{max_length}>>>.')  # noqa: E501  # fmt: skip

        user_agent = cls._user_agent()
        if min_length <= len(user_agent) <= max_length:
            return user_agent

        length = randint(a=min_length, b=max_length)  # noqa: S311
        while len(user_agent) < length:
            user_agent += cls._user_agent()

        user_agent = user_agent[:length]
        if user_agent != user_agent.strip():
            user_agent = user_agent[:-1] + choice(seq=ascii_lowercase)  # noqa: S311  # pragma: no cover

        return user_agent[:length]

    @classmethod
    def _user_agent(cls) -> str:
        """
        Create the user agent of a random desktop, Android or iOS browser.

        Returns:
            str: Complete user agent string.
        """
        return create_browser_user_agent()

    @classmethod
    def of_length(cls, *, length: int) -> str:
        """
        Create a random user agent value of a specific `length`.

        Args:
            length (int): Length of the user agent. Must be >= 1.

        Raises:
            TypeError: If `length` is not an integer.
            ValueError: If `length` is not greater than 0.

        Returns:
            str: A randomly generated user agent value of the provided length.

        Example:
        ```python
        from object_mother_pattern.mothers.internet import UserAgentMother

        agent = UserAgentMother.of_length(length=100)
        print(agent)
        # >>> Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/134.0.0.0 Safari/537.36
        ```
        """
        return cls.create(min_length=length, max_length=length)

    @classmethod
    def invalid_value(cls) -> str:
        """
        Create an invalid user agent value.

        Returns:
            str: Invalid user agent string.

        Example:
        ```python
        from object_mother_pattern.mothers.internet import UserAgentMother

        value = UserAgentMother.invalid_value()
        print(value.isprintable())
        # >>> False
        ```
        """
        return StringMother.invalid_value()
