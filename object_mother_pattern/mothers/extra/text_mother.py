"""
TextMother module.
"""

from sys import version_info

if version_info >= (3, 12):
    from typing import override  # pragma: no cover
else:
    from typing_extensions import override  # pragma: no cover


from string import ascii_lowercase
from typing import assert_never

from value_object_pattern.usables import PositiveIntegerValueObject, StringValueObject

from object_mother_pattern.models import BaseMother
from object_mother_pattern.models._random import choice, choices, randint
from object_mother_pattern.mothers import StringCase
from object_mother_pattern.mothers._string_case_value_object import StringCaseValueObject
from object_mother_pattern.mothers.money.cryptocurrencies.utils import get_bip39_words
from object_mother_pattern.mothers.primitives.string_mother import StringMother


class TextMother(BaseMother[str]):
    """
    TextMother class is responsible for creating random text values.

    Example:
    ```python
    from object_mother_pattern.mothers.extra import TextMother

    text = TextMother.create()
    print(text)
    # >>> Policy Writer Media Something  Drug Television Blue Buy
    # >>> Less Explain Most Recently Movie  Less Try Board Care Would
    # >>> Would Stuff Thought Keep Mention Fast Government  Note Some Process
    # >>> Official Experience Risk Hair  Either Oil Could Also Physical
    # >>> College Anything Current Tell Mrs Mrs Station
    # >>> Network Leader Wide Language  Fall Water Cover Yes
    # >>> Second Remain If Hit  Evening Money Person Four
    # >>> Without Cultural Community  Expert Blood Effect Picture Fly Laugh Seek
    # >>> Data Off Late Usually Chair Well Situation  Wish Carry Traditional Involve Left Set Car
    # >>> Show Security Build Two Approach Situation Good Page Magazine Process Tablek.
    ```
    """

    @classmethod
    @override
    def create(  # noqa: C901
        cls,
        *,
        value: str | None = None,
        min_length: int = 1,
        max_length: int = 1024,
        string_case: StringCase | str | None = None,
    ) -> str:
        """
        Create a random text. If a specific text value is provided via `value`, it is returned after
        validation. Otherwise, a random string value is generated with the provided `min_length`, `max_length` (both
        included). If `string_case` is None, a random case is chosen from the available StringCase options.

        Args:
            value (str | None, optional): Text value. Defaults to None.
            min_length (int, optional): Minimum length of the text. Must be >= 1. Defaults to 1.
            max_length (int, optional): Maximum length of the text. Must be >= 1 and >= `min_length`. Defaults to 1024.
            string_case (StringCase | str | None, optional): The case of the text. Defaults to None.

        Raises:
            TypeError: If `value` is not a string.
            TypeError: If `min_length` is not an integer.
            TypeError: If `max_length` is not an integer.
            ValueError: If `min_length` is less than 1.
            ValueError: If `max_length` is less than 1.
            ValueError: If `min_length` is greater than `max_length`.
            TypeError: If `string_case` is not a StringCase or its string value.

        Returns:
            str: Random text value of length between `min_length` and `max_length` (inclusive).

        Example:
        ```python
        from object_mother_pattern.mothers.extra import TextMother

        text = TextMother.create()
        print(text)
        # >>> Policy Writer Media Something  Drug Television Blue Buy
        # >>> Less Explain Most Recently Movie  Less Try Board Care Would
        # >>> Would Stuff Thought Keep Mention Fast Government  Note Some Process
        # >>> Official Experience Risk Hair  Either Oil Could Also Physical
        # >>> College Anything Current Tell Mrs Mrs Station
        # >>> Network Leader Wide Language  Fall Water Cover Yes
        # >>> Second Remain If Hit  Evening Money Person Four
        # >>> Without Cultural Community  Expert Blood Effect Picture Fly Laugh Seek
        # >>> Data Off Late Usually Chair Well Situation  Wish Carry Traditional Involve Left Set Car
        # >>> Show Security Build Two Approach Situation Good Page Magazine Process Tablek.
        ```
        """
        if value is not None:
            StringValueObject(value=value, title=cls.__name__)

            return value

        PositiveIntegerValueObject(value=min_length, title=cls.__name__, parameter='min_length')

        PositiveIntegerValueObject(value=max_length, title=cls.__name__, parameter='max_length')

        if min_length > max_length:
            raise ValueError(f'{cls.__name__} min_length <<<{min_length}>>> must be lower than or equal to max_length <<<{max_length}>>>.')  # noqa: E501  # fmt: skip

        if string_case is None:
            string_case = StringCase(value=choice(seq=tuple(StringCase)))  # noqa: S311

        string_case = StringCaseValueObject(value=string_case, title=cls.__name__, parameter='string_case').value

        length = randint(a=min_length, b=max_length)  # noqa: S311

        text = cls._sentence()
        while len(text) < length:
            text += choice(seq=(' ', '\n')) + cls._sentence()  # noqa: S311

        text = text[:length]

        # The cut can leave a space or a period before the final period, so a letter replaces it
        if length > 1 and not text[-2].isalpha():
            text = text[:-2] + choice(seq=ascii_lowercase) + text[-1]  # noqa: S311  # pragma: no cover

        text = text[:-1] + '.'

        match string_case:
            case StringCase.LOWERCASE:
                text = text.lower()

            case StringCase.UPPERCASE:
                text = text.upper()

            case StringCase.MIXEDCASE:
                text = ''.join(choice(seq=(char.upper(), char.lower())) for char in text)  # noqa: S311

            case _:  # pragma: no cover
                assert_never(string_case)

        return text

    @classmethod
    def _sentence(cls) -> str:
        """
        Create a sentence of random English words.

        Returns:
            str: Capitalized sentence that ends with a period.
        """
        words = choices(population=get_bip39_words(), k=randint(a=4, b=10))  # noqa: S311

        return ' '.join(words).capitalize() + '.'

    @classmethod
    def empty(cls) -> str:
        """
        Create an empty string value.

        Returns:
            str: Empty string.

        Example:
        ```python
        from object_mother_pattern.mothers import StringMother

        string = StringMother.empty()
        print(string)
        # >>>
        ```
        """
        return ''

    @classmethod
    def of_length(cls, *, length: int) -> str:
        """
        Create a string value of a specific length, using all characters (lowercase, uppercase, and digits) of length
        `length`.

        Args:
            length (int): Length of the string. Must be >= 0.

        Raises:
            TypeError: If `length` is not an integer.
            ValueError: If `length` is less than 0.

        Returns:
            str: Random string value of a specific length of length `length`.

        Example:
        ```python
        from object_mother_pattern.mothers.extra import TextMother

        text = TextMother.of_length(length=10)
        print(text)
        # >>> SOUTHERNT.
        ```
        """
        return cls.create(min_length=length, max_length=length)

    @classmethod
    def invalid_value(cls) -> str:
        """
        Create an invalid text value.

        Returns:
            str: Invalid text string.

        Example:
        ```python
        from object_mother_pattern.mothers.extra import TextMother

        value = TextMother.invalid_value()
        print(value.isprintable())
        # >>> False
        ```
        """
        return StringMother.invalid_value()
