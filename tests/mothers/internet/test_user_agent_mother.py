from re import escape

from pytest import MonkeyPatch, mark, raises as assert_raises

from object_mother_pattern.mothers import IntegerMother
from object_mother_pattern.mothers.internet import UserAgentMother


def _short_user_agent(cls: type[UserAgentMother]) -> str:
    return 'short-agent'


@mark.unit_testing
def test_user_agent_mother_create_method_happy_path() -> None:
    value = UserAgentMother.create()

    assert type(value) is str
    assert 64 <= len(value) <= 256
    assert value.isprintable()
    assert value == value.strip()


@mark.unit_testing
def test_user_agent_mother_create_method_extends_short_generated_user_agent(monkeypatch: MonkeyPatch) -> None:
    monkeypatch.setattr(UserAgentMother, '_user_agent', classmethod(_short_user_agent))

    value = UserAgentMother.create(min_length=30, max_length=30)

    assert type(value) is str
    assert value == 'short-agentshort-agentshort-ag'


@mark.unit_testing
def test_user_agent_mother_create_method_value() -> None:
    custom = UserAgentMother.create()

    assert UserAgentMother.create(value=custom) == custom


@mark.unit_testing
def test_user_agent_mother_create_method_invalid_value_type() -> None:
    value = UserAgentMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'UserAgentMother value <<<{value}>>> must be a string. Got <<<{type(value).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        UserAgentMother.create(value=value)


@mark.unit_testing
def test_user_agent_mother_create_method_invalid_value_format() -> None:
    value = UserAgentMother.invalid_value()

    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'UserAgentMother value <<<{value}>>> contains invalid characters. Only printable characters are allowed.'),  # noqa: E501
    ):  # fmt: skip
        UserAgentMother.create(value=value)


@mark.unit_testing
def test_user_agent_mother_create_method_invalid_min_length_type() -> None:
    min_length = IntegerMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'UserAgentMother min_length <<<{min_length}>>> must be an integer. Got <<<{type(min_length).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        UserAgentMother.create(min_length=min_length)


@mark.unit_testing
def test_user_agent_mother_create_method_invalid_max_length_type() -> None:
    max_length = IntegerMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'UserAgentMother max_length <<<{max_length}>>> must be an integer. Got <<<{type(max_length).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        UserAgentMother.create(max_length=max_length)


@mark.unit_testing
def test_user_agent_mother_create_method_min_length_too_small() -> None:
    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern='UserAgentMother min_length <<<0>>> must be a positive integer.'),
    ):
        UserAgentMother.create(min_length=0)


@mark.unit_testing
def test_user_agent_mother_create_method_min_length_too_small_random() -> None:
    min_length = IntegerMother.negative()

    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'UserAgentMother min_length <<<{min_length}>>> must be a positive integer.'),
    ):
        UserAgentMother.create(min_length=min_length)


@mark.unit_testing
def test_user_agent_mother_create_method_max_length_too_small() -> None:
    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern='UserAgentMother max_length <<<0>>> must be a positive integer.'),
    ):
        UserAgentMother.create(max_length=0)


@mark.unit_testing
def test_user_agent_mother_create_method_max_length_too_small_random() -> None:
    max_length = IntegerMother.negative()

    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'UserAgentMother max_length <<<{max_length}>>> must be a positive integer.'),
    ):
        UserAgentMother.create(max_length=max_length)


@mark.unit_testing
def test_user_agent_mother_create_method_min_length_greater_than_max_length() -> None:
    min_length = IntegerMother.create(min=2)
    max_length = min_length - 1

    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'UserAgentMother min_length <<<{min_length}>>> must be lower than or equal to max_length <<<{max_length}>>>.'),  # noqa: E501
    ):  # fmt: skip
        UserAgentMother.create(min_length=min_length, max_length=max_length)


@mark.unit_testing
def test_user_agent_mother_of_length_method_happy_path() -> None:
    length = IntegerMother.positive()
    value = UserAgentMother.of_length(length=length)

    assert type(value) is str
    assert len(value) == length


@mark.unit_testing
def test_user_agent_mother_invalid_value_method() -> None:
    value = UserAgentMother.invalid_value()

    assert type(value) is str
    assert not value.isprintable()


@mark.unit_testing
def test_user_agent_mother_create_method_default_range_is_complete_user_agent() -> None:
    for _ in range(2000):
        value = UserAgentMother.create()

        assert 64 <= len(value) <= 256
        assert value.startswith('Mozilla/5.0 (')
        assert value.count('Mozilla/5.0') == 1
        assert '{' not in value
        assert value[-1].isdigit()


@mark.unit_testing
def test_user_agent_mother_create_method_every_browser() -> None:
    values = ' '.join(UserAgentMother.create() for _ in range(2000))

    for browser in ('Chrome/', 'Edg/', 'OPR/', 'Vivaldi/', 'Firefox/', 'Version/', 'EdgA/', 'SamsungBrowser/', 'CriOS/', 'FxiOS/', 'EdgiOS/'):  # noqa: E501  # fmt: skip
        assert browser in values
