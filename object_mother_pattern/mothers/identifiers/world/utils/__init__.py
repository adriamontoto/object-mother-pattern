from functools import lru_cache
from importlib.resources import files


def _read_lines(file_name: str) -> tuple[str, ...]:
    """
    Read the non-empty and non-comment lines of a static data file of this package.

    Args:
        file_name (str): The name of the data file.

    Returns:
        tuple[str, ...]: The stripped lines of the file, excluding comments and empty lines.
    """
    lines = (
        files('object_mother_pattern.mothers.identifiers.world.utils')
        .joinpath(file_name)
        .read_text(encoding='utf-8')
        .splitlines()
    )

    return tuple(stripped_line for line in lines if not line.startswith('#') and (stripped_line := line.strip()))


@lru_cache(maxsize=1)
def get_iso3166_alpha2_codes() -> tuple[str, ...]:
    """
    Get ISO 3166-1 alpha-2 country codes.

    Returns:
        tuple[str, ...]: The ISO 3166-1 alpha-2 country codes in upper case.

    References:
        ISO 3166-1 alpha-2 codes: https://en.wikipedia.org/wiki/List_of_ISO_3166_country_codes
    """
    return tuple(code.upper() for code in _read_lines(file_name='iso3166_alpha2_codes.txt'))


@lru_cache(maxsize=1)
def get_iso3166_alpha3_codes() -> tuple[str, ...]:
    """
    Get ISO 3166-1 alpha-3 country codes.

    Returns:
        tuple[str, ...]: The ISO 3166-1 alpha-3 country codes in upper case.

    References:
        ISO 3166-1 alpha-3 codes: https://en.wikipedia.org/wiki/List_of_ISO_3166_country_codes
    """
    return tuple(code.upper() for code in _read_lines(file_name='iso3166_alpha3_codes.txt'))


@lru_cache(maxsize=1)
def get_iso3166_numeric_codes() -> tuple[int, ...]:
    """
    Get ISO 3166-1 numeric country codes.

    Returns:
        tuple[int, ...]: The ISO 3166-1 numeric country codes.

    References:
        ISO 3166-1 numeric codes: https://en.wikipedia.org/wiki/List_of_ISO_3166_country_codes
    """
    return tuple(int(code) for code in _read_lines(file_name='iso3166_numeric_codes.txt'))


@lru_cache(maxsize=1)
def get_country_tlds() -> tuple[str, ...]:
    """
    Get country code top-level domains.

    Returns:
        tuple[str, ...]: The country code top-level domains in lower case with a leading '.'.

    References:
        Country code top-level domains: https://en.wikipedia.org/wiki/List_of_ISO_3166_country_codes
    """
    return tuple(f'.{tld.lower().lstrip(".")}' for tld in _read_lines(file_name='country_tlds.txt'))


@lru_cache(maxsize=1)
def get_phone_codes() -> tuple[str, ...]:
    """
    Get international phone country codes.

    Returns:
        tuple[str, ...]: The unique international phone country codes with a leading '+'.

    References:
        Phone country codes: https://en.wikipedia.org/wiki/List_of_ISO_3166_country_codes
    """
    return tuple(f'+{phone_code.lstrip("+")}' for phone_code in _read_lines(file_name='phone_codes.txt'))


@lru_cache(maxsize=1)
def get_bcp47_language_subtags() -> tuple[str, ...]:
    """
    Get two-letter BCP 47 language subtags, without the deprecated ones.

    Returns:
        tuple[str, ...]: The two-letter language subtags in lower case.

    References:
        IANA Language Subtag Registry: https://www.iana.org/assignments/language-subtag-registry
    """
    return tuple(subtag.lower() for subtag in _read_lines(file_name='bcp47_language_subtags.txt'))
