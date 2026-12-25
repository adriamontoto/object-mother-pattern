from functools import lru_cache
from importlib.resources import files


@lru_cache(maxsize=1)
def get_iso4217_alpha3_codes() -> tuple[str, ...]:
    """
    Get ISO 4217 alphabetic currency codes.

    Returns:
        tuple[str, ...]: The ISO 4217 alphabetic currency codes in upper case.

    References:
        ISO 4217 currency codes: https://www.iso.org/iso-4217-currency-codes.html
    """
    lines = (
        files('object_mother_pattern.mothers.money.utils')
        .joinpath('iso4217_alpha3_codes.txt')
        .read_text(encoding='utf-8')
        .splitlines()
    )

    return tuple(stripped for line in lines if (stripped := line.strip().upper()) and not stripped.startswith('#'))
