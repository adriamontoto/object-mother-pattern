from re import escape, fullmatch

from pytest import mark, raises as assert_raises

from object_mother_pattern.mothers.dates import CronExpressionMother


@mark.unit_testing
def test_cron_expression_mother_create_method_happy_path() -> None:
    limits = ((0, 59), (0, 23), (1, 31), (1, 12), (0, 6))

    for _ in range(500):
        value = CronExpressionMother.create()
        fields = value.split(' ')

        assert type(value) is str
        assert len(fields) == 5
        for field, (minimum, maximum) in zip(fields, limits, strict=True):
            assert fullmatch(pattern=r'\*|\*/\d+|\d+|\d+-\d+|\d+(,\d+)+', string=field)

            if field.startswith('*/'):
                assert 2 <= int(field[2:]) <= maximum - minimum
            elif field != '*':
                numbers = [int(number) for number in field.replace('-', ',').split(',')]
                assert numbers == sorted(set(numbers))
                assert minimum <= numbers[0] <= numbers[-1] <= maximum


@mark.unit_testing
def test_cron_expression_mother_create_method_value() -> None:
    value = CronExpressionMother.create()

    assert CronExpressionMother.create(value=value) == value


@mark.unit_testing
def test_cron_expression_mother_create_method_invalid_value_type() -> None:
    value = CronExpressionMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'CronExpressionMother value <<<{value}>>> must be a string. Got <<<{type(value).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        CronExpressionMother.create(value=value)


@mark.unit_testing
def test_cron_expression_mother_create_method_invalid_value_format() -> None:
    value = CronExpressionMother.invalid_value()

    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'CronExpressionMother value <<<{value}>>> is not a valid cron expression with minute, hour, day of month, month, and day of week fields.'),  # noqa: E501
    ):  # fmt: skip
        CronExpressionMother.create(value=value)


@mark.unit_testing
def test_cron_expression_mother_invalid_type_method() -> None:
    assert type(CronExpressionMother.invalid_type()) is not str


@mark.unit_testing
def test_cron_expression_mother_invalid_value_method() -> None:
    value = CronExpressionMother.invalid_value()

    assert type(value) is str
    assert not value.isprintable()
