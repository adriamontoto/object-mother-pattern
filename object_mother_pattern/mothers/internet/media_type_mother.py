"""
MediaTypeMother module.
"""

from sys import version_info

if version_info >= (3, 12):
    from typing import override  # pragma: no cover
else:
    from typing_extensions import override  # pragma: no cover


from value_object_pattern.usables.internet import MediaTypeValueObject

from object_mother_pattern.models import BaseMother
from object_mother_pattern.models._random import choice
from object_mother_pattern.mothers.primitives.string_mother import StringMother


class MediaTypeMother(BaseMother[str]):
    """
    MediaTypeMother class is responsible for creating valid media type (MIME type) values. Generated values are
    common registered media types in lower case, without parameters. Use `with_parameters` to add a parameter.

    References:
        IANA Media Types: https://www.iana.org/assignments/media-types/media-types.xhtml

    Example:
    ```python
    from object_mother_pattern.mothers.internet import MediaTypeMother

    media_type = MediaTypeMother.create()
    print(media_type)
    # >>> application/json
    ```
    """

    _MEDIA_TYPES: tuple[str, ...] = (
        'application/gzip',
        'application/json',
        'application/octet-stream',
        'application/pdf',
        'application/problem+json',
        'application/xml',
        'application/zip',
        'audio/mpeg',
        'audio/ogg',
        'font/woff2',
        'image/gif',
        'image/jpeg',
        'image/png',
        'image/svg+xml',
        'image/webp',
        'text/css',
        'text/csv',
        'text/html',
        'text/javascript',
        'text/plain',
        'video/mp4',
        'video/webm',
    )
    _TEXT_MEDIA_TYPES: tuple[str, ...] = ('text/css', 'text/csv', 'text/html', 'text/plain')
    _CHARSETS: tuple[str, ...] = ('iso-8859-1', 'us-ascii', 'utf-8')

    @classmethod
    @override
    def create(cls, *, value: str | None = None) -> str:
        """
        Create a random media type. If a specific value is provided via `value`, it is returned after validation.
        Otherwise, a random valid media type is generated.

        Args:
            value (str | None, optional): Specific value to return. Defaults to None.

        Raises:
            TypeError: If the provided `value` is not a string.
            ValueError: If the provided `value` does not have a valid format.

        Returns:
            str: A valid media type.

        Example:
        ```python
        from object_mother_pattern.mothers.internet import MediaTypeMother

        media_type = MediaTypeMother.create()
        print(media_type)
        # >>> application/json
        ```
        """
        if value is not None:
            MediaTypeValueObject(value=value, title=cls.__name__)

            return value

        return choice(seq=cls._MEDIA_TYPES)  # noqa: S311

    @classmethod
    def with_parameters(cls) -> str:
        """
        Create a random text media type that has a `charset` parameter.

        Returns:
            str: A media type such as `text/html; charset=utf-8`.

        Example:
        ```python
        from object_mother_pattern.mothers.internet import MediaTypeMother

        media_type = MediaTypeMother.with_parameters()
        print(media_type)
        # >>> text/html; charset=utf-8
        ```
        """
        return f'{choice(seq=cls._TEXT_MEDIA_TYPES)}; charset={choice(seq=cls._CHARSETS)}'  # noqa: S311

    @classmethod
    def invalid_value(cls) -> str:
        """
        Create an invalid media type value.

        Returns:
            str: Invalid media type string.

        Example:
        ```python
        from object_mother_pattern.mothers.internet import MediaTypeMother

        value = MediaTypeMother.invalid_value()
        print(value.isprintable())
        # >>> False
        ```
        """
        return StringMother.invalid_value()
