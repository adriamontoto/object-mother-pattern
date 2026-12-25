from functools import lru_cache
from importlib.resources import files


@lru_cache(maxsize=1)
def get_first_names() -> tuple[str, ...]:
    """
    Get common first names.

    Returns:
        tuple[str, ...]: The first names, capitalized and made only of ASCII letters.
    """
    lines = (
        files('object_mother_pattern.mothers.people.utils')
        .joinpath('first_names.txt')
        .read_text(encoding='utf-8')
        .splitlines()
    )

    return tuple(stripped for line in lines if (stripped := line.strip()) and not stripped.startswith('#'))


@lru_cache(maxsize=1)
def get_last_names() -> tuple[str, ...]:
    """
    Get common last names.

    Returns:
        tuple[str, ...]: The last names, capitalized and made only of ASCII letters.
    """
    lines = (
        files('object_mother_pattern.mothers.people.utils')
        .joinpath('last_names.txt')
        .read_text(encoding='utf-8')
        .splitlines()
    )

    return tuple(stripped for line in lines if (stripped := line.strip()) and not stripped.startswith('#'))
