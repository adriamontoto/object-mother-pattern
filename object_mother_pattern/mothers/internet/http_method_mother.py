"""
HttpMethodMother module.
"""

from sys import version_info

if version_info >= (3, 12):
    from typing import override  # pragma: no cover
else:
    from typing_extensions import override  # pragma: no cover


from value_object_pattern.usables.internet import HttpMethodValueObject

from object_mother_pattern.models import BaseMother
from object_mother_pattern.models._random import choice
from object_mother_pattern.mothers.primitives.string_mother import StringMother


class HttpMethodMother(BaseMother[str]):
    """
    HttpMethodMother class is responsible for creating random HTTP request method values.

    Generated values are one of `CONNECT`, `DELETE`, `GET`, `HEAD`, `OPTIONS`, `PATCH`, `POST`, `PUT`, `QUERY`, or
    `TRACE`, in the uppercase form required by HTTP method names. Named helpers create each supported method.

    References:
        IANA HTTP Method Registry: https://www.iana.org/assignments/http-methods/http-methods.xhtml

    Example:
    ```python
    from object_mother_pattern.mothers.internet import HttpMethodMother

    method = HttpMethodMother.create()
    print(method)
    # >>> POST
    ```
    """

    _METHODS: tuple[str, ...] = (
        'CONNECT',
        'DELETE',
        'GET',
        'HEAD',
        'OPTIONS',
        'PATCH',
        'POST',
        'PUT',
        'QUERY',
        'TRACE',
    )

    @classmethod
    @override
    def create(cls, *, value: str | None = None) -> str:
        """
        Create a random HTTP request method value. If a specific method value is provided via `value`, it is returned
        after validation. Otherwise, a random supported HTTP request method value is generated.

        Args:
            value (str | None, optional): Specific value to return. Defaults to None.

        Raises:
            TypeError: If the provided `value` is not a string.
            ValueError: If the provided `value` does not have a valid format.

        Returns:
            str: A randomly generated HTTP request method value.

        Example:
        ```python
        from object_mother_pattern.mothers.internet import HttpMethodMother

        method = HttpMethodMother.create()
        print(method)
        # >>> POST
        ```
        """
        if value is not None:
            HttpMethodValueObject(value=value, title=cls.__name__)

            return value

        return choice(seq=cls._METHODS)  # noqa: S311

    @classmethod
    def connect(cls) -> str:
        """
        Create the `CONNECT` HTTP request method value.

        Returns:
            str: The `CONNECT` HTTP request method value.

        Example:
        ```python
        from object_mother_pattern.mothers.internet import HttpMethodMother

        method = HttpMethodMother.connect()
        print(method)
        # >>> CONNECT
        ```
        """
        return 'CONNECT'

    @classmethod
    def delete(cls) -> str:
        """
        Create the `DELETE` HTTP request method value.

        Returns:
            str: The `DELETE` HTTP request method value.

        Example:
        ```python
        from object_mother_pattern.mothers.internet import HttpMethodMother

        method = HttpMethodMother.delete()
        print(method)
        # >>> DELETE
        ```
        """
        return 'DELETE'

    @classmethod
    def get(cls) -> str:
        """
        Create the `GET` HTTP request method value.

        Returns:
            str: The `GET` HTTP request method value.

        Example:
        ```python
        from object_mother_pattern.mothers.internet import HttpMethodMother

        method = HttpMethodMother.get()
        print(method)
        # >>> GET
        ```
        """
        return 'GET'

    @classmethod
    def head(cls) -> str:
        """
        Create the `HEAD` HTTP request method value.

        Returns:
            str: The `HEAD` HTTP request method value.

        Example:
        ```python
        from object_mother_pattern.mothers.internet import HttpMethodMother

        method = HttpMethodMother.head()
        print(method)
        # >>> HEAD
        ```
        """
        return 'HEAD'

    @classmethod
    def options(cls) -> str:
        """
        Create the `OPTIONS` HTTP request method value.

        Returns:
            str: The `OPTIONS` HTTP request method value.

        Example:
        ```python
        from object_mother_pattern.mothers.internet import HttpMethodMother

        method = HttpMethodMother.options()
        print(method)
        # >>> OPTIONS
        ```
        """
        return 'OPTIONS'

    @classmethod
    def patch(cls) -> str:
        """
        Create the `PATCH` HTTP request method value.

        Returns:
            str: The `PATCH` HTTP request method value.

        Example:
        ```python
        from object_mother_pattern.mothers.internet import HttpMethodMother

        method = HttpMethodMother.patch()
        print(method)
        # >>> PATCH
        ```
        """
        return 'PATCH'

    @classmethod
    def post(cls) -> str:
        """
        Create the `POST` HTTP request method value.

        Returns:
            str: The `POST` HTTP request method value.

        Example:
        ```python
        from object_mother_pattern.mothers.internet import HttpMethodMother

        method = HttpMethodMother.post()
        print(method)
        # >>> POST
        ```
        """
        return 'POST'

    @classmethod
    def put(cls) -> str:
        """
        Create the `PUT` HTTP request method value.

        Returns:
            str: The `PUT` HTTP request method value.

        Example:
        ```python
        from object_mother_pattern.mothers.internet import HttpMethodMother

        method = HttpMethodMother.put()
        print(method)
        # >>> PUT
        ```
        """
        return 'PUT'

    @classmethod
    def query(cls) -> str:
        """
        Create the `QUERY` HTTP request method value.

        Returns:
            str: The `QUERY` HTTP request method value.

        Example:
        ```python
        from object_mother_pattern.mothers.internet import HttpMethodMother

        method = HttpMethodMother.query()
        print(method)
        # >>> QUERY
        ```
        """
        return 'QUERY'

    @classmethod
    def trace(cls) -> str:
        """
        Create the `TRACE` HTTP request method value.

        Returns:
            str: The `TRACE` HTTP request method value.

        Example:
        ```python
        from object_mother_pattern.mothers.internet import HttpMethodMother

        method = HttpMethodMother.trace()
        print(method)
        # >>> TRACE
        ```
        """
        return 'TRACE'

    @classmethod
    def invalid_value(cls) -> str:
        """
        Create an invalid HTTP request method value.

        Returns:
            str: Invalid HTTP request method string.

        Example:
        ```python
        from object_mother_pattern.mothers.internet import HttpMethodMother

        value = HttpMethodMother.invalid_value()
        print(value.isprintable())
        # >>> False
        ```
        """
        return StringMother.invalid_value()
