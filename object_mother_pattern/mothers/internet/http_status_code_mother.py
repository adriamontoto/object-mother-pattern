"""
HttpStatusCodeMother module.
"""

from sys import version_info

if version_info >= (3, 12):
    from typing import override  # pragma: no cover
else:
    from typing_extensions import override  # pragma: no cover


from value_object_pattern.usables.internet import HttpStatusCodeValueObject

from object_mother_pattern.models import BaseMother
from object_mother_pattern.mothers.primitives.integer_mother import IntegerMother


class HttpStatusCodeMother(BaseMother[int]):
    """
    HttpStatusCodeMother class is responsible for creating random HTTP response status code values.

    Generated values cover the inclusive HTTP status code range from `100` through `599`, including unassigned codes
    reserved for future extensions within the five HTTP response classes. Class helpers create a random code within a
    single response class, and named helpers create each registered status code.

    References:
        RFC 9110, Status Codes: https://www.rfc-editor.org/rfc/rfc9110.html#name-status-codes
        IANA HTTP Status Code Registry: https://www.iana.org/assignments/http-status-codes/http-status-codes.xhtml

    Example:
    ```python
    from object_mother_pattern.mothers.internet import HttpStatusCodeMother

    status_code = HttpStatusCodeMother.create()
    print(status_code)
    # >>> 200
    ```
    """

    _MIN_STATUS_CODE: int = 100
    _MAX_STATUS_CODE: int = 599

    @classmethod
    @override
    def create(cls, *, value: int | None = None) -> int:
        """
        Create a random HTTP response status code value. If a specific status code value is provided via `value`, it
        is returned after validation. Otherwise, a random status code value from `100` through `599` is generated.

        Args:
            value (int | None, optional): Specific value to return. Defaults to None.

        Raises:
            TypeError: If the provided `value` is not an integer.
            ValueError: If the provided `value` does not have a valid format.

        Returns:
            int: A randomly generated HTTP response status code value.

        Example:
        ```python
        from object_mother_pattern.mothers.internet import HttpStatusCodeMother

        status_code = HttpStatusCodeMother.create()
        print(status_code)
        # >>> 200
        ```
        """
        if value is not None:
            HttpStatusCodeValueObject(value=value, title=cls.__name__)

            return value

        return IntegerMother.create(min=cls._MIN_STATUS_CODE, max=cls._MAX_STATUS_CODE)

    @classmethod
    def informational(cls) -> int:
        """
        Create a random informational (`1xx`) HTTP status code value from `100` through `199`.

        Returns:
            int: A randomly generated informational HTTP status code value.

        Example:
        ```python
        from object_mother_pattern.mothers.internet import HttpStatusCodeMother

        status_code = HttpStatusCodeMother.informational()
        print(status_code)
        # >>> 103
        ```
        """
        return IntegerMother.create(min=100, max=199)

    @classmethod
    def successful(cls) -> int:
        """
        Create a random successful (`2xx`) HTTP status code value from `200` through `299`.

        Returns:
            int: A randomly generated successful HTTP status code value.

        Example:
        ```python
        from object_mother_pattern.mothers.internet import HttpStatusCodeMother

        status_code = HttpStatusCodeMother.successful()
        print(status_code)
        # >>> 201
        ```
        """
        return IntegerMother.create(min=200, max=299)

    @classmethod
    def redirection(cls) -> int:
        """
        Create a random redirection (`3xx`) HTTP status code value from `300` through `399`.

        Returns:
            int: A randomly generated redirection HTTP status code value.

        Example:
        ```python
        from object_mother_pattern.mothers.internet import HttpStatusCodeMother

        status_code = HttpStatusCodeMother.redirection()
        print(status_code)
        # >>> 302
        ```
        """
        return IntegerMother.create(min=300, max=399)

    @classmethod
    def client_error(cls) -> int:
        """
        Create a random client error (`4xx`) HTTP status code value from `400` through `499`.

        Returns:
            int: A randomly generated client error HTTP status code value.

        Example:
        ```python
        from object_mother_pattern.mothers.internet import HttpStatusCodeMother

        status_code = HttpStatusCodeMother.client_error()
        print(status_code)
        # >>> 404
        ```
        """
        return IntegerMother.create(min=400, max=499)

    @classmethod
    def server_error(cls) -> int:
        """
        Create a random server error (`5xx`) HTTP status code value from `500` through `599`.

        Returns:
            int: A randomly generated server error HTTP status code value.

        Example:
        ```python
        from object_mother_pattern.mothers.internet import HttpStatusCodeMother

        status_code = HttpStatusCodeMother.server_error()
        print(status_code)
        # >>> 503
        ```
        """
        return IntegerMother.create(min=500, max=599)

    @classmethod
    def continue_(cls) -> int:
        """
        Create the `100 Continue` HTTP status code value.

        Returns:
            int: The `100 Continue` HTTP status code value.

        Example:
        ```python
        from object_mother_pattern.mothers.internet import HttpStatusCodeMother

        status_code = HttpStatusCodeMother.continue_()
        print(status_code)
        # >>> 100
        ```
        """
        return 100

    @classmethod
    def switching_protocols(cls) -> int:
        """
        Create the `101 Switching Protocols` HTTP status code value.

        Returns:
            int: The `101 Switching Protocols` HTTP status code value.

        Example:
        ```python
        from object_mother_pattern.mothers.internet import HttpStatusCodeMother

        status_code = HttpStatusCodeMother.switching_protocols()
        print(status_code)
        # >>> 101
        ```
        """
        return 101

    @classmethod
    def processing(cls) -> int:
        """
        Create the `102 Processing` HTTP status code value.

        Returns:
            int: The `102 Processing` HTTP status code value.

        Example:
        ```python
        from object_mother_pattern.mothers.internet import HttpStatusCodeMother

        status_code = HttpStatusCodeMother.processing()
        print(status_code)
        # >>> 102
        ```
        """
        return 102

    @classmethod
    def early_hints(cls) -> int:
        """
        Create the `103 Early Hints` HTTP status code value.

        Returns:
            int: The `103 Early Hints` HTTP status code value.

        Example:
        ```python
        from object_mother_pattern.mothers.internet import HttpStatusCodeMother

        status_code = HttpStatusCodeMother.early_hints()
        print(status_code)
        # >>> 103
        ```
        """
        return 103

    @classmethod
    def upload_resumption_supported(cls) -> int:
        """
        Create the `104 Upload Resumption Supported` HTTP status code value.

        Returns:
            int: The `104 Upload Resumption Supported` HTTP status code value.

        Example:
        ```python
        from object_mother_pattern.mothers.internet import HttpStatusCodeMother

        status_code = HttpStatusCodeMother.upload_resumption_supported()
        print(status_code)
        # >>> 104
        ```
        """
        return 104

    @classmethod
    def ok(cls) -> int:
        """
        Create the `200 OK` HTTP status code value.

        Returns:
            int: The `200 OK` HTTP status code value.

        Example:
        ```python
        from object_mother_pattern.mothers.internet import HttpStatusCodeMother

        status_code = HttpStatusCodeMother.ok()
        print(status_code)
        # >>> 200
        ```
        """
        return 200

    @classmethod
    def created(cls) -> int:
        """
        Create the `201 Created` HTTP status code value.

        Returns:
            int: The `201 Created` HTTP status code value.

        Example:
        ```python
        from object_mother_pattern.mothers.internet import HttpStatusCodeMother

        status_code = HttpStatusCodeMother.created()
        print(status_code)
        # >>> 201
        ```
        """
        return 201

    @classmethod
    def accepted(cls) -> int:
        """
        Create the `202 Accepted` HTTP status code value.

        Returns:
            int: The `202 Accepted` HTTP status code value.

        Example:
        ```python
        from object_mother_pattern.mothers.internet import HttpStatusCodeMother

        status_code = HttpStatusCodeMother.accepted()
        print(status_code)
        # >>> 202
        ```
        """
        return 202

    @classmethod
    def non_authoritative_information(cls) -> int:
        """
        Create the `203 Non-Authoritative Information` HTTP status code value.

        Returns:
            int: The `203 Non-Authoritative Information` HTTP status code value.

        Example:
        ```python
        from object_mother_pattern.mothers.internet import HttpStatusCodeMother

        status_code = HttpStatusCodeMother.non_authoritative_information()
        print(status_code)
        # >>> 203
        ```
        """
        return 203

    @classmethod
    def no_content(cls) -> int:
        """
        Create the `204 No Content` HTTP status code value.

        Returns:
            int: The `204 No Content` HTTP status code value.

        Example:
        ```python
        from object_mother_pattern.mothers.internet import HttpStatusCodeMother

        status_code = HttpStatusCodeMother.no_content()
        print(status_code)
        # >>> 204
        ```
        """
        return 204

    @classmethod
    def reset_content(cls) -> int:
        """
        Create the `205 Reset Content` HTTP status code value.

        Returns:
            int: The `205 Reset Content` HTTP status code value.

        Example:
        ```python
        from object_mother_pattern.mothers.internet import HttpStatusCodeMother

        status_code = HttpStatusCodeMother.reset_content()
        print(status_code)
        # >>> 205
        ```
        """
        return 205

    @classmethod
    def partial_content(cls) -> int:
        """
        Create the `206 Partial Content` HTTP status code value.

        Returns:
            int: The `206 Partial Content` HTTP status code value.

        Example:
        ```python
        from object_mother_pattern.mothers.internet import HttpStatusCodeMother

        status_code = HttpStatusCodeMother.partial_content()
        print(status_code)
        # >>> 206
        ```
        """
        return 206

    @classmethod
    def multi_status(cls) -> int:
        """
        Create the `207 Multi-Status` HTTP status code value.

        Returns:
            int: The `207 Multi-Status` HTTP status code value.

        Example:
        ```python
        from object_mother_pattern.mothers.internet import HttpStatusCodeMother

        status_code = HttpStatusCodeMother.multi_status()
        print(status_code)
        # >>> 207
        ```
        """
        return 207

    @classmethod
    def already_reported(cls) -> int:
        """
        Create the `208 Already Reported` HTTP status code value.

        Returns:
            int: The `208 Already Reported` HTTP status code value.

        Example:
        ```python
        from object_mother_pattern.mothers.internet import HttpStatusCodeMother

        status_code = HttpStatusCodeMother.already_reported()
        print(status_code)
        # >>> 208
        ```
        """
        return 208

    @classmethod
    def im_used(cls) -> int:
        """
        Create the `226 IM Used` HTTP status code value.

        Returns:
            int: The `226 IM Used` HTTP status code value.

        Example:
        ```python
        from object_mother_pattern.mothers.internet import HttpStatusCodeMother

        status_code = HttpStatusCodeMother.im_used()
        print(status_code)
        # >>> 226
        ```
        """
        return 226

    @classmethod
    def multiple_choices(cls) -> int:
        """
        Create the `300 Multiple Choices` HTTP status code value.

        Returns:
            int: The `300 Multiple Choices` HTTP status code value.

        Example:
        ```python
        from object_mother_pattern.mothers.internet import HttpStatusCodeMother

        status_code = HttpStatusCodeMother.multiple_choices()
        print(status_code)
        # >>> 300
        ```
        """
        return 300

    @classmethod
    def moved_permanently(cls) -> int:
        """
        Create the `301 Moved Permanently` HTTP status code value.

        Returns:
            int: The `301 Moved Permanently` HTTP status code value.

        Example:
        ```python
        from object_mother_pattern.mothers.internet import HttpStatusCodeMother

        status_code = HttpStatusCodeMother.moved_permanently()
        print(status_code)
        # >>> 301
        ```
        """
        return 301

    @classmethod
    def found(cls) -> int:
        """
        Create the `302 Found` HTTP status code value.

        Returns:
            int: The `302 Found` HTTP status code value.

        Example:
        ```python
        from object_mother_pattern.mothers.internet import HttpStatusCodeMother

        status_code = HttpStatusCodeMother.found()
        print(status_code)
        # >>> 302
        ```
        """
        return 302

    @classmethod
    def see_other(cls) -> int:
        """
        Create the `303 See Other` HTTP status code value.

        Returns:
            int: The `303 See Other` HTTP status code value.

        Example:
        ```python
        from object_mother_pattern.mothers.internet import HttpStatusCodeMother

        status_code = HttpStatusCodeMother.see_other()
        print(status_code)
        # >>> 303
        ```
        """
        return 303

    @classmethod
    def not_modified(cls) -> int:
        """
        Create the `304 Not Modified` HTTP status code value.

        Returns:
            int: The `304 Not Modified` HTTP status code value.

        Example:
        ```python
        from object_mother_pattern.mothers.internet import HttpStatusCodeMother

        status_code = HttpStatusCodeMother.not_modified()
        print(status_code)
        # >>> 304
        ```
        """
        return 304

    @classmethod
    def use_proxy(cls) -> int:
        """
        Create the `305 Use Proxy` HTTP status code value.

        Returns:
            int: The `305 Use Proxy` HTTP status code value.

        Example:
        ```python
        from object_mother_pattern.mothers.internet import HttpStatusCodeMother

        status_code = HttpStatusCodeMother.use_proxy()
        print(status_code)
        # >>> 305
        ```
        """
        return 305

    @classmethod
    def unused(cls) -> int:
        """
        Create the `306 Unused` HTTP status code value.

        Returns:
            int: The `306 Unused` HTTP status code value.

        Example:
        ```python
        from object_mother_pattern.mothers.internet import HttpStatusCodeMother

        status_code = HttpStatusCodeMother.unused()
        print(status_code)
        # >>> 306
        ```
        """
        return 306

    @classmethod
    def temporary_redirect(cls) -> int:
        """
        Create the `307 Temporary Redirect` HTTP status code value.

        Returns:
            int: The `307 Temporary Redirect` HTTP status code value.

        Example:
        ```python
        from object_mother_pattern.mothers.internet import HttpStatusCodeMother

        status_code = HttpStatusCodeMother.temporary_redirect()
        print(status_code)
        # >>> 307
        ```
        """
        return 307

    @classmethod
    def permanent_redirect(cls) -> int:
        """
        Create the `308 Permanent Redirect` HTTP status code value.

        Returns:
            int: The `308 Permanent Redirect` HTTP status code value.

        Example:
        ```python
        from object_mother_pattern.mothers.internet import HttpStatusCodeMother

        status_code = HttpStatusCodeMother.permanent_redirect()
        print(status_code)
        # >>> 308
        ```
        """
        return 308

    @classmethod
    def bad_request(cls) -> int:
        """
        Create the `400 Bad Request` HTTP status code value.

        Returns:
            int: The `400 Bad Request` HTTP status code value.

        Example:
        ```python
        from object_mother_pattern.mothers.internet import HttpStatusCodeMother

        status_code = HttpStatusCodeMother.bad_request()
        print(status_code)
        # >>> 400
        ```
        """
        return 400

    @classmethod
    def unauthorized(cls) -> int:
        """
        Create the `401 Unauthorized` HTTP status code value.

        Returns:
            int: The `401 Unauthorized` HTTP status code value.

        Example:
        ```python
        from object_mother_pattern.mothers.internet import HttpStatusCodeMother

        status_code = HttpStatusCodeMother.unauthorized()
        print(status_code)
        # >>> 401
        ```
        """
        return 401

    @classmethod
    def payment_required(cls) -> int:
        """
        Create the `402 Payment Required` HTTP status code value.

        Returns:
            int: The `402 Payment Required` HTTP status code value.

        Example:
        ```python
        from object_mother_pattern.mothers.internet import HttpStatusCodeMother

        status_code = HttpStatusCodeMother.payment_required()
        print(status_code)
        # >>> 402
        ```
        """
        return 402

    @classmethod
    def forbidden(cls) -> int:
        """
        Create the `403 Forbidden` HTTP status code value.

        Returns:
            int: The `403 Forbidden` HTTP status code value.

        Example:
        ```python
        from object_mother_pattern.mothers.internet import HttpStatusCodeMother

        status_code = HttpStatusCodeMother.forbidden()
        print(status_code)
        # >>> 403
        ```
        """
        return 403

    @classmethod
    def not_found(cls) -> int:
        """
        Create the `404 Not Found` HTTP status code value.

        Returns:
            int: The `404 Not Found` HTTP status code value.

        Example:
        ```python
        from object_mother_pattern.mothers.internet import HttpStatusCodeMother

        status_code = HttpStatusCodeMother.not_found()
        print(status_code)
        # >>> 404
        ```
        """
        return 404

    @classmethod
    def method_not_allowed(cls) -> int:
        """
        Create the `405 Method Not Allowed` HTTP status code value.

        Returns:
            int: The `405 Method Not Allowed` HTTP status code value.

        Example:
        ```python
        from object_mother_pattern.mothers.internet import HttpStatusCodeMother

        status_code = HttpStatusCodeMother.method_not_allowed()
        print(status_code)
        # >>> 405
        ```
        """
        return 405

    @classmethod
    def not_acceptable(cls) -> int:
        """
        Create the `406 Not Acceptable` HTTP status code value.

        Returns:
            int: The `406 Not Acceptable` HTTP status code value.

        Example:
        ```python
        from object_mother_pattern.mothers.internet import HttpStatusCodeMother

        status_code = HttpStatusCodeMother.not_acceptable()
        print(status_code)
        # >>> 406
        ```
        """
        return 406

    @classmethod
    def proxy_authentication_required(cls) -> int:
        """
        Create the `407 Proxy Authentication Required` HTTP status code value.

        Returns:
            int: The `407 Proxy Authentication Required` HTTP status code value.

        Example:
        ```python
        from object_mother_pattern.mothers.internet import HttpStatusCodeMother

        status_code = HttpStatusCodeMother.proxy_authentication_required()
        print(status_code)
        # >>> 407
        ```
        """
        return 407

    @classmethod
    def request_timeout(cls) -> int:
        """
        Create the `408 Request Timeout` HTTP status code value.

        Returns:
            int: The `408 Request Timeout` HTTP status code value.

        Example:
        ```python
        from object_mother_pattern.mothers.internet import HttpStatusCodeMother

        status_code = HttpStatusCodeMother.request_timeout()
        print(status_code)
        # >>> 408
        ```
        """
        return 408

    @classmethod
    def conflict(cls) -> int:
        """
        Create the `409 Conflict` HTTP status code value.

        Returns:
            int: The `409 Conflict` HTTP status code value.

        Example:
        ```python
        from object_mother_pattern.mothers.internet import HttpStatusCodeMother

        status_code = HttpStatusCodeMother.conflict()
        print(status_code)
        # >>> 409
        ```
        """
        return 409

    @classmethod
    def gone(cls) -> int:
        """
        Create the `410 Gone` HTTP status code value.

        Returns:
            int: The `410 Gone` HTTP status code value.

        Example:
        ```python
        from object_mother_pattern.mothers.internet import HttpStatusCodeMother

        status_code = HttpStatusCodeMother.gone()
        print(status_code)
        # >>> 410
        ```
        """
        return 410

    @classmethod
    def length_required(cls) -> int:
        """
        Create the `411 Length Required` HTTP status code value.

        Returns:
            int: The `411 Length Required` HTTP status code value.

        Example:
        ```python
        from object_mother_pattern.mothers.internet import HttpStatusCodeMother

        status_code = HttpStatusCodeMother.length_required()
        print(status_code)
        # >>> 411
        ```
        """
        return 411

    @classmethod
    def precondition_failed(cls) -> int:
        """
        Create the `412 Precondition Failed` HTTP status code value.

        Returns:
            int: The `412 Precondition Failed` HTTP status code value.

        Example:
        ```python
        from object_mother_pattern.mothers.internet import HttpStatusCodeMother

        status_code = HttpStatusCodeMother.precondition_failed()
        print(status_code)
        # >>> 412
        ```
        """
        return 412

    @classmethod
    def content_too_large(cls) -> int:
        """
        Create the `413 Content Too Large` HTTP status code value.

        Returns:
            int: The `413 Content Too Large` HTTP status code value.

        Example:
        ```python
        from object_mother_pattern.mothers.internet import HttpStatusCodeMother

        status_code = HttpStatusCodeMother.content_too_large()
        print(status_code)
        # >>> 413
        ```
        """
        return 413

    @classmethod
    def uri_too_long(cls) -> int:
        """
        Create the `414 URI Too Long` HTTP status code value.

        Returns:
            int: The `414 URI Too Long` HTTP status code value.

        Example:
        ```python
        from object_mother_pattern.mothers.internet import HttpStatusCodeMother

        status_code = HttpStatusCodeMother.uri_too_long()
        print(status_code)
        # >>> 414
        ```
        """
        return 414

    @classmethod
    def unsupported_media_type(cls) -> int:
        """
        Create the `415 Unsupported Media Type` HTTP status code value.

        Returns:
            int: The `415 Unsupported Media Type` HTTP status code value.

        Example:
        ```python
        from object_mother_pattern.mothers.internet import HttpStatusCodeMother

        status_code = HttpStatusCodeMother.unsupported_media_type()
        print(status_code)
        # >>> 415
        ```
        """
        return 415

    @classmethod
    def range_not_satisfiable(cls) -> int:
        """
        Create the `416 Range Not Satisfiable` HTTP status code value.

        Returns:
            int: The `416 Range Not Satisfiable` HTTP status code value.

        Example:
        ```python
        from object_mother_pattern.mothers.internet import HttpStatusCodeMother

        status_code = HttpStatusCodeMother.range_not_satisfiable()
        print(status_code)
        # >>> 416
        ```
        """
        return 416

    @classmethod
    def expectation_failed(cls) -> int:
        """
        Create the `417 Expectation Failed` HTTP status code value.

        Returns:
            int: The `417 Expectation Failed` HTTP status code value.

        Example:
        ```python
        from object_mother_pattern.mothers.internet import HttpStatusCodeMother

        status_code = HttpStatusCodeMother.expectation_failed()
        print(status_code)
        # >>> 417
        ```
        """
        return 417

    @classmethod
    def im_a_teapot(cls) -> int:
        """
        Create the `418 I'm a Teapot` HTTP status code value.

        Returns:
            int: The `418 I'm a Teapot` HTTP status code value.

        Example:
        ```python
        from object_mother_pattern.mothers.internet import HttpStatusCodeMother

        status_code = HttpStatusCodeMother.im_a_teapot()
        print(status_code)
        # >>> 418
        ```
        """
        return 418

    @classmethod
    def misdirected_request(cls) -> int:
        """
        Create the `421 Misdirected Request` HTTP status code value.

        Returns:
            int: The `421 Misdirected Request` HTTP status code value.

        Example:
        ```python
        from object_mother_pattern.mothers.internet import HttpStatusCodeMother

        status_code = HttpStatusCodeMother.misdirected_request()
        print(status_code)
        # >>> 421
        ```
        """
        return 421

    @classmethod
    def unprocessable_content(cls) -> int:
        """
        Create the `422 Unprocessable Content` HTTP status code value.

        Returns:
            int: The `422 Unprocessable Content` HTTP status code value.

        Example:
        ```python
        from object_mother_pattern.mothers.internet import HttpStatusCodeMother

        status_code = HttpStatusCodeMother.unprocessable_content()
        print(status_code)
        # >>> 422
        ```
        """
        return 422

    @classmethod
    def locked(cls) -> int:
        """
        Create the `423 Locked` HTTP status code value.

        Returns:
            int: The `423 Locked` HTTP status code value.

        Example:
        ```python
        from object_mother_pattern.mothers.internet import HttpStatusCodeMother

        status_code = HttpStatusCodeMother.locked()
        print(status_code)
        # >>> 423
        ```
        """
        return 423

    @classmethod
    def failed_dependency(cls) -> int:
        """
        Create the `424 Failed Dependency` HTTP status code value.

        Returns:
            int: The `424 Failed Dependency` HTTP status code value.

        Example:
        ```python
        from object_mother_pattern.mothers.internet import HttpStatusCodeMother

        status_code = HttpStatusCodeMother.failed_dependency()
        print(status_code)
        # >>> 424
        ```
        """
        return 424

    @classmethod
    def too_early(cls) -> int:
        """
        Create the `425 Too Early` HTTP status code value.

        Returns:
            int: The `425 Too Early` HTTP status code value.

        Example:
        ```python
        from object_mother_pattern.mothers.internet import HttpStatusCodeMother

        status_code = HttpStatusCodeMother.too_early()
        print(status_code)
        # >>> 425
        ```
        """
        return 425

    @classmethod
    def upgrade_required(cls) -> int:
        """
        Create the `426 Upgrade Required` HTTP status code value.

        Returns:
            int: The `426 Upgrade Required` HTTP status code value.

        Example:
        ```python
        from object_mother_pattern.mothers.internet import HttpStatusCodeMother

        status_code = HttpStatusCodeMother.upgrade_required()
        print(status_code)
        # >>> 426
        ```
        """
        return 426

    @classmethod
    def precondition_required(cls) -> int:
        """
        Create the `428 Precondition Required` HTTP status code value.

        Returns:
            int: The `428 Precondition Required` HTTP status code value.

        Example:
        ```python
        from object_mother_pattern.mothers.internet import HttpStatusCodeMother

        status_code = HttpStatusCodeMother.precondition_required()
        print(status_code)
        # >>> 428
        ```
        """
        return 428

    @classmethod
    def too_many_requests(cls) -> int:
        """
        Create the `429 Too Many Requests` HTTP status code value.

        Returns:
            int: The `429 Too Many Requests` HTTP status code value.

        Example:
        ```python
        from object_mother_pattern.mothers.internet import HttpStatusCodeMother

        status_code = HttpStatusCodeMother.too_many_requests()
        print(status_code)
        # >>> 429
        ```
        """
        return 429

    @classmethod
    def request_header_fields_too_large(cls) -> int:
        """
        Create the `431 Request Header Fields Too Large` HTTP status code value.

        Returns:
            int: The `431 Request Header Fields Too Large` HTTP status code value.

        Example:
        ```python
        from object_mother_pattern.mothers.internet import HttpStatusCodeMother

        status_code = HttpStatusCodeMother.request_header_fields_too_large()
        print(status_code)
        # >>> 431
        ```
        """
        return 431

    @classmethod
    def unavailable_for_legal_reasons(cls) -> int:
        """
        Create the `451 Unavailable For Legal Reasons` HTTP status code value.

        Returns:
            int: The `451 Unavailable For Legal Reasons` HTTP status code value.

        Example:
        ```python
        from object_mother_pattern.mothers.internet import HttpStatusCodeMother

        status_code = HttpStatusCodeMother.unavailable_for_legal_reasons()
        print(status_code)
        # >>> 451
        ```
        """
        return 451

    @classmethod
    def internal_server_error(cls) -> int:
        """
        Create the `500 Internal Server Error` HTTP status code value.

        Returns:
            int: The `500 Internal Server Error` HTTP status code value.

        Example:
        ```python
        from object_mother_pattern.mothers.internet import HttpStatusCodeMother

        status_code = HttpStatusCodeMother.internal_server_error()
        print(status_code)
        # >>> 500
        ```
        """
        return 500

    @classmethod
    def not_implemented(cls) -> int:
        """
        Create the `501 Not Implemented` HTTP status code value.

        Returns:
            int: The `501 Not Implemented` HTTP status code value.

        Example:
        ```python
        from object_mother_pattern.mothers.internet import HttpStatusCodeMother

        status_code = HttpStatusCodeMother.not_implemented()
        print(status_code)
        # >>> 501
        ```
        """
        return 501

    @classmethod
    def bad_gateway(cls) -> int:
        """
        Create the `502 Bad Gateway` HTTP status code value.

        Returns:
            int: The `502 Bad Gateway` HTTP status code value.

        Example:
        ```python
        from object_mother_pattern.mothers.internet import HttpStatusCodeMother

        status_code = HttpStatusCodeMother.bad_gateway()
        print(status_code)
        # >>> 502
        ```
        """
        return 502

    @classmethod
    def service_unavailable(cls) -> int:
        """
        Create the `503 Service Unavailable` HTTP status code value.

        Returns:
            int: The `503 Service Unavailable` HTTP status code value.

        Example:
        ```python
        from object_mother_pattern.mothers.internet import HttpStatusCodeMother

        status_code = HttpStatusCodeMother.service_unavailable()
        print(status_code)
        # >>> 503
        ```
        """
        return 503

    @classmethod
    def gateway_timeout(cls) -> int:
        """
        Create the `504 Gateway Timeout` HTTP status code value.

        Returns:
            int: The `504 Gateway Timeout` HTTP status code value.

        Example:
        ```python
        from object_mother_pattern.mothers.internet import HttpStatusCodeMother

        status_code = HttpStatusCodeMother.gateway_timeout()
        print(status_code)
        # >>> 504
        ```
        """
        return 504

    @classmethod
    def http_version_not_supported(cls) -> int:
        """
        Create the `505 HTTP Version Not Supported` HTTP status code value.

        Returns:
            int: The `505 HTTP Version Not Supported` HTTP status code value.

        Example:
        ```python
        from object_mother_pattern.mothers.internet import HttpStatusCodeMother

        status_code = HttpStatusCodeMother.http_version_not_supported()
        print(status_code)
        # >>> 505
        ```
        """
        return 505

    @classmethod
    def variant_also_negotiates(cls) -> int:
        """
        Create the `506 Variant Also Negotiates` HTTP status code value.

        Returns:
            int: The `506 Variant Also Negotiates` HTTP status code value.

        Example:
        ```python
        from object_mother_pattern.mothers.internet import HttpStatusCodeMother

        status_code = HttpStatusCodeMother.variant_also_negotiates()
        print(status_code)
        # >>> 506
        ```
        """
        return 506

    @classmethod
    def insufficient_storage(cls) -> int:
        """
        Create the `507 Insufficient Storage` HTTP status code value.

        Returns:
            int: The `507 Insufficient Storage` HTTP status code value.

        Example:
        ```python
        from object_mother_pattern.mothers.internet import HttpStatusCodeMother

        status_code = HttpStatusCodeMother.insufficient_storage()
        print(status_code)
        # >>> 507
        ```
        """
        return 507

    @classmethod
    def loop_detected(cls) -> int:
        """
        Create the `508 Loop Detected` HTTP status code value.

        Returns:
            int: The `508 Loop Detected` HTTP status code value.

        Example:
        ```python
        from object_mother_pattern.mothers.internet import HttpStatusCodeMother

        status_code = HttpStatusCodeMother.loop_detected()
        print(status_code)
        # >>> 508
        ```
        """
        return 508

    @classmethod
    def not_extended(cls) -> int:
        """
        Create the `510 Not Extended` HTTP status code value.

        Returns:
            int: The `510 Not Extended` HTTP status code value.

        Example:
        ```python
        from object_mother_pattern.mothers.internet import HttpStatusCodeMother

        status_code = HttpStatusCodeMother.not_extended()
        print(status_code)
        # >>> 510
        ```
        """
        return 510

    @classmethod
    def network_authentication_required(cls) -> int:
        """
        Create the `511 Network Authentication Required` HTTP status code value.

        Returns:
            int: The `511 Network Authentication Required` HTTP status code value.

        Example:
        ```python
        from object_mother_pattern.mothers.internet import HttpStatusCodeMother

        status_code = HttpStatusCodeMother.network_authentication_required()
        print(status_code)
        # >>> 511
        ```
        """
        return 511

    @classmethod
    def invalid_value(cls) -> int:
        """
        Create an invalid HTTP response status code value.

        Returns:
            int: An integer outside the inclusive `100` through `599` HTTP status code range.

        Example:
        ```python
        from object_mother_pattern.mothers.internet import HttpStatusCodeMother

        value = HttpStatusCodeMother.invalid_value()
        print(value)
        # >>> 621
        ```
        """
        return IntegerMother.out_of_range(min=cls._MIN_STATUS_CODE, max=cls._MAX_STATUS_CODE)
