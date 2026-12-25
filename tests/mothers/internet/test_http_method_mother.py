from re import escape

from pytest import mark, raises as assert_raises
from value_object_pattern.usables.internet import HttpMethodValueObject

from object_mother_pattern.mothers.internet import HttpMethodMother


@mark.unit_testing
def test_http_method_mother_create_method_happy_path() -> None:
    value = HttpMethodMother.create()

    assert type(value) is str
    assert HttpMethodValueObject(value=value).value == value


@mark.unit_testing
def test_http_method_mother_create_method_value() -> None:
    value = HttpMethodMother.create()

    assert HttpMethodMother.create(value=value) == value


@mark.unit_testing
def test_http_method_mother_create_method_invalid_value_type() -> None:
    value = HttpMethodMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'HttpMethodMother value <<<{value}>>> must be a string. Got <<<{type(value).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        HttpMethodMother.create(value=value)


@mark.unit_testing
def test_http_method_mother_create_method_invalid_value_format() -> None:
    value = HttpMethodMother.invalid_value()

    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'HttpMethodMother value <<<{value}>>> is not a supported HTTP method.'),
    ):
        HttpMethodMother.create(value=value)


@mark.unit_testing
def test_http_method_mother_connect_method() -> None:
    value = HttpMethodMother.connect()

    assert value == 'CONNECT'
    assert HttpMethodValueObject(value=value).value == 'CONNECT'


@mark.unit_testing
def test_http_method_mother_delete_method() -> None:
    value = HttpMethodMother.delete()

    assert value == 'DELETE'
    assert HttpMethodValueObject(value=value).value == 'DELETE'


@mark.unit_testing
def test_http_method_mother_get_method() -> None:
    value = HttpMethodMother.get()

    assert value == 'GET'
    assert HttpMethodValueObject(value=value).value == 'GET'


@mark.unit_testing
def test_http_method_mother_head_method() -> None:
    value = HttpMethodMother.head()

    assert value == 'HEAD'
    assert HttpMethodValueObject(value=value).value == 'HEAD'


@mark.unit_testing
def test_http_method_mother_options_method() -> None:
    value = HttpMethodMother.options()

    assert value == 'OPTIONS'
    assert HttpMethodValueObject(value=value).value == 'OPTIONS'


@mark.unit_testing
def test_http_method_mother_patch_method() -> None:
    value = HttpMethodMother.patch()

    assert value == 'PATCH'
    assert HttpMethodValueObject(value=value).value == 'PATCH'


@mark.unit_testing
def test_http_method_mother_post_method() -> None:
    value = HttpMethodMother.post()

    assert value == 'POST'
    assert HttpMethodValueObject(value=value).value == 'POST'


@mark.unit_testing
def test_http_method_mother_put_method() -> None:
    value = HttpMethodMother.put()

    assert value == 'PUT'
    assert HttpMethodValueObject(value=value).value == 'PUT'


@mark.unit_testing
def test_http_method_mother_query_method() -> None:
    value = HttpMethodMother.query()

    assert value == 'QUERY'
    assert HttpMethodValueObject(value=value).value == 'QUERY'


@mark.unit_testing
def test_http_method_mother_trace_method() -> None:
    value = HttpMethodMother.trace()

    assert value == 'TRACE'
    assert HttpMethodValueObject(value=value).value == 'TRACE'


@mark.unit_testing
def test_http_method_mother_invalid_type_method() -> None:
    assert type(HttpMethodMother.invalid_type()) is not str


@mark.unit_testing
def test_http_method_mother_invalid_value_method() -> None:
    value = HttpMethodMother.invalid_value()

    assert type(value) is str
    assert not value.isprintable()


@mark.unit_testing
def test_http_method_mother_invalid_value_method_is_rejected_by_value_object() -> None:
    with assert_raises(
        expected_exception=ValueError,
        match=r'(?s)HttpMethodValueObject value <<<.*>>> is not a supported HTTP method\.',
    ):
        HttpMethodValueObject(value=HttpMethodMother.invalid_value())
