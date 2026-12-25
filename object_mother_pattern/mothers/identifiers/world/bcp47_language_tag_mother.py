"""
Bcp47LanguageTagMother module.
"""

from sys import version_info

if version_info >= (3, 12):
    from typing import override  # pragma: no cover
else:
    from typing_extensions import override  # pragma: no cover


from value_object_pattern.usables.identifiers.world import Bcp47LanguageTagValueObject

from object_mother_pattern.models import BaseMother
from object_mother_pattern.models._random import choice
from object_mother_pattern.mothers.primitives.string_mother import StringMother

from .utils import get_bcp47_language_subtags, get_iso3166_alpha2_codes


class Bcp47LanguageTagMother(BaseMother[str]):
    """
    Bcp47LanguageTagMother class is responsible for creating valid BCP 47 language tag values. Generated values are a
    two-letter language subtag, with or without a two-letter region subtag. Scripts, variants and extensions are not
    generated, and the language and region are chosen independently.

    References:
        BCP 47: https://www.rfc-editor.org/info/bcp47

    Example:
    ```python
    from object_mother_pattern.mothers.identifiers.world import Bcp47LanguageTagMother

    language_tag = Bcp47LanguageTagMother.create()
    print(language_tag)
    # >>> es-ES
    ```
    """

    @classmethod
    @override
    def create(cls, *, value: str | None = None) -> str:
        """
        Create a random BCP 47 language tag. If a specific value is provided via `value`, it is returned after
        validation. Otherwise, a random valid BCP 47 language tag is generated.

        Args:
            value (str | None, optional): Specific value to return. Defaults to None.

        Raises:
            TypeError: If the provided `value` is not a string.
            ValueError: If the provided `value` does not have a valid format.

        Returns:
            str: A valid BCP 47 language tag.

        Example:
        ```python
        from object_mother_pattern.mothers.identifiers.world import Bcp47LanguageTagMother

        language_tag = Bcp47LanguageTagMother.create()
        print(language_tag)
        # >>> es-ES
        ```
        """
        if value is not None:
            Bcp47LanguageTagValueObject(value=value, title=cls.__name__)

            return value

        return choice(seq=(cls.language, cls.language_region))()  # noqa: S311

    @classmethod
    def language(cls) -> str:
        """
        Create a random BCP 47 language tag that only has a language subtag.

        Returns:
            str: A language tag such as `es`.

        Example:
        ```python
        from object_mother_pattern.mothers.identifiers.world import Bcp47LanguageTagMother

        tag = Bcp47LanguageTagMother.language()
        print(tag)
        # >>> ml
        ```
        """
        return choice(seq=get_bcp47_language_subtags())  # noqa: S311

    @classmethod
    def language_region(cls) -> str:
        """
        Create a random BCP 47 language tag that has a language subtag and a region subtag.

        Returns:
            str: A language tag such as `es-ES`.

        Example:
        ```python
        from object_mother_pattern.mothers.identifiers.world import Bcp47LanguageTagMother

        tag = Bcp47LanguageTagMother.language_region()
        print(tag)
        # >>> sm-DZ
        ```
        """
        return f'{cls.language()}-{choice(seq=get_iso3166_alpha2_codes())}'  # noqa: S311

    @classmethod
    def invalid_value(cls) -> str:
        """
        Create an invalid BCP 47 language tag value.

        Returns:
            str: Invalid BCP 47 language tag string.

        Example:
        ```python
        from object_mother_pattern.mothers.identifiers.world import Bcp47LanguageTagMother

        value = Bcp47LanguageTagMother.invalid_value()
        print(value.isprintable())
        # >>> False
        ```
        """
        return StringMother.invalid_value()
