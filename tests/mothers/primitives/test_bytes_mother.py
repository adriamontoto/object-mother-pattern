from re import escape

from pytest import mark, raises as assert_raises

from object_mother_pattern.mothers import BytesMother, IntegerMother


@mark.unit_testing
def test_bytes_mother_create_method_happy_path() -> None:
    value = BytesMother.create()

    assert type(value) is bytes
    assert 0 <= len(value) <= 128


@mark.unit_testing
def test_bytes_mother_create_method_value() -> None:
    value = BytesMother.create()

    assert BytesMother.create(value=value) == value


@mark.unit_testing
def test_bytes_mother_create_method_invalid_value_type() -> None:
    value = BytesMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'BytesMother value <<<{value}>>> must be bytes. Got <<<{type(value).__name__}>>> type.'),
    ):
        BytesMother.create(value=value)


@mark.unit_testing
def test_bytes_mother_create_method_min_length_value() -> None:
    BytesMother.create(min_length=0)


@mark.unit_testing
def test_bytes_mother_create_method_min_length_random_value() -> None:
    min_length = IntegerMother.positive()

    BytesMother.create(min_length=min_length)


@mark.unit_testing
def test_bytes_mother_create_method_invalid_min_length_type() -> None:
    min_length = IntegerMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'BytesMother min_length <<<{min_length}>>> must be an integer. Got <<<{type(min_length).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        BytesMother.create(min_length=min_length)


@mark.unit_testing
def test_bytes_mother_create_method_min_length_negative_value() -> None:
    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern='BytesMother min_length <<<-1>>> must be a positive or zero integer.'),
    ):
        BytesMother.create(min_length=-1)


@mark.unit_testing
def test_bytes_mother_create_method_min_length_random_negative_value() -> None:
    min_length = IntegerMother.negative()

    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'BytesMother min_length <<<{min_length}>>> must be a positive or zero integer.'),
    ):
        BytesMother.create(min_length=min_length)


@mark.unit_testing
def test_bytes_mother_create_method_max_length_value() -> None:
    BytesMother.create(max_length=1)


@mark.unit_testing
def test_bytes_mother_create_method_max_length_random_value() -> None:
    max_length = IntegerMother.positive()

    BytesMother.create(max_length=max_length)


@mark.unit_testing
def test_bytes_mother_create_method_invalid_max_length_type() -> None:
    max_length = IntegerMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'BytesMother max_length <<<{max_length}>>> must be an integer. Got <<<{type(max_length).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        BytesMother.create(max_length=max_length)


@mark.unit_testing
def test_bytes_mother_create_method_max_length_negative_value() -> None:
    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern='BytesMother max_length <<<-1>>> must be a positive or zero integer.'),
    ):
        BytesMother.create(max_length=-1)


@mark.unit_testing
def test_bytes_mother_create_method_max_length_random_negative_value() -> None:
    max_length = IntegerMother.negative()

    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'BytesMother max_length <<<{max_length}>>> must be a positive or zero integer.'),
    ):
        BytesMother.create(max_length=max_length)


@mark.unit_testing
def test_bytes_mother_create_method_min_length_greater_than_max_length() -> None:
    min_length = IntegerMother.create(min=0, max=15)
    max_length = IntegerMother.create(min=16, max=32)

    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'BytesMother min_length <<<{max_length}>>> must be lower than or equal to max_length <<<{min_length}>>>.'),  # noqa: E501
    ):  # fmt: skip
        BytesMother.create(min_length=max_length, max_length=min_length)


@mark.unit_testing
def test_bytes_mother_empty_method_happy_path() -> None:
    value = BytesMother.empty()

    assert type(value) is bytes
    assert len(value) == 0


@mark.unit_testing
def test_bytes_mother_of_length_method_happy_path() -> None:
    length = IntegerMother.positive()
    value = BytesMother.of_length(length=length)

    assert type(value) is bytes
    assert len(value) == length


@mark.unit_testing
def test_bytes_mother_of_length_method_invalid_length_type() -> None:
    length = IntegerMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'BytesMother length <<<{length}>>> must be an integer. Got <<<{type(length).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        BytesMother.of_length(length=length)


@mark.unit_testing
def test_bytes_mother_of_length_method_length_value() -> None:
    BytesMother.of_length(length=1)


@mark.unit_testing
def test_bytes_mother_of_length_method_length_negative_value() -> None:
    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern='BytesMother length <<<0>>> must be a positive integer.'),
    ):
        BytesMother.of_length(length=0)


@mark.unit_testing
def test_bytes_mother_of_length_method_length_value_random_negative() -> None:
    length = IntegerMother.negative()

    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'BytesMother length <<<{length}>>> must be a positive integer.'),
    ):
        BytesMother.of_length(length=length)


@mark.unit_testing
def test_bytes_mother_invalid_type_method() -> None:
    assert type(BytesMother.invalid_type()) is not bytes
