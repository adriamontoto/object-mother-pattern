from pathlib import Path

from pytest import MonkeyPatch, mark

from object_mother_pattern.mothers.people.utils import get_first_names, get_last_names


@mark.unit_testing
def test_get_first_names_method_happy_path() -> None:
    names = get_first_names()

    assert type(names) is tuple
    assert len(names) > 0
    assert len(set(names)) == len(names)
    assert all(name.isascii() and name.isalpha() for name in names)
    assert all(name == name.capitalize() for name in names)


@mark.unit_testing
def test_get_first_names_method_is_cached() -> None:
    assert get_first_names() is get_first_names()


@mark.unit_testing
def test_get_first_names_method_outside_project_root(tmp_path: Path, monkeypatch: MonkeyPatch) -> None:
    get_first_names.cache_clear()
    monkeypatch.chdir(tmp_path)

    assert len(get_first_names()) > 0


@mark.unit_testing
def test_get_last_names_method_happy_path() -> None:
    names = get_last_names()

    assert type(names) is tuple
    assert len(names) > 0
    assert len(set(names)) == len(names)
    assert all(name.isascii() and name.isalpha() for name in names)
    assert all(name == name.capitalize() for name in names)


@mark.unit_testing
def test_get_last_names_method_is_cached() -> None:
    assert get_last_names() is get_last_names()


@mark.unit_testing
def test_get_last_names_method_outside_project_root(tmp_path: Path, monkeypatch: MonkeyPatch) -> None:
    get_last_names.cache_clear()
    monkeypatch.chdir(tmp_path)

    assert len(get_last_names()) > 0
