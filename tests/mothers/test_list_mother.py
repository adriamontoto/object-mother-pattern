from re import escape

from pytest import mark, raises as assert_raises

from object_mother_pattern.models import ListMother
from object_mother_pattern.mothers import IntegerMother, StringMother


@mark.unit_testing
def test_list_mother_create_method_happy_path() -> None:
    value = ListMother.create(min_length=1, max_length=3, item_mother=IntegerMother.create)

    assert type(value) is list
    assert 1 <= len(value) <= 3
    assert all(type(item) is int for item in value)


@mark.unit_testing
def test_list_mother_create_method_default_items() -> None:
    value: list[object] = ListMother.create(min_length=2, max_length=2)

    assert value == [None, None]


@mark.unit_testing
def test_list_mother_create_method_with_string_item_mother() -> None:
    value = ListMother.create(min_length=3, max_length=3, item_mother=StringMother.create)

    assert type(value) is list
    assert len(value) == 3
    assert all(type(item) is str for item in value)


@mark.unit_testing
def test_list_mother_create_method_with_value() -> None:
    value = [IntegerMother.create()]

    assert ListMother.create(value=value) is value


@mark.unit_testing
def test_list_mother_create_method_invalid_value_type() -> None:
    value = ListMother.invalid_type(remove_types=(list,))

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'ListMother value <<<{value}>>> must be a list. Got <<<{type(value).__name__}>>> type.'),
    ):
        ListMother.create(value=value)


@mark.unit_testing
def test_list_mother_create_method_invalid_min_length_type() -> None:
    min_length = IntegerMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'ListMother min_length <<<{min_length}>>> must be an integer. Got <<<{type(min_length).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        ListMother.create(min_length=min_length)


@mark.unit_testing
def test_list_mother_create_method_invalid_max_length_type() -> None:
    max_length = IntegerMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'ListMother max_length <<<{max_length}>>> must be an integer. Got <<<{type(max_length).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        ListMother.create(max_length=max_length)


@mark.unit_testing
def test_list_mother_create_method_negative_min_length() -> None:
    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern='ListMother min_length <<<-1>>> must be a positive or zero integer.'),
    ):
        ListMother.create(min_length=-1)


@mark.unit_testing
def test_list_mother_create_method_negative_max_length() -> None:
    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern='ListMother max_length <<<-1>>> must be a positive or zero integer.'),
    ):
        ListMother.create(max_length=-1)


@mark.unit_testing
def test_list_mother_create_method_min_length_greater_than_max_length() -> None:
    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern='ListMother min_length <<<2>>> must be lower than or equal to max_length <<<1>>>.'),
    ):
        ListMother.create(min_length=2, max_length=1)


@mark.unit_testing
def test_list_mother_create_method_invalid_item_mother_type() -> None:
    item_mother = ListMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'ListMother item_mother <<<{item_mother}>>> must be callable. Got <<<{type(item_mother).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        ListMother.create(item_mother=item_mother)


@mark.unit_testing
def test_list_mother_empty_method_happy_path() -> None:
    assert ListMother.empty() == []


@mark.unit_testing
def test_list_mother_of_length_method_happy_path() -> None:
    value = ListMother.of_length(length=3, item_mother=IntegerMother.create)

    assert len(value) == 3
    assert all(type(item) is int for item in value)
