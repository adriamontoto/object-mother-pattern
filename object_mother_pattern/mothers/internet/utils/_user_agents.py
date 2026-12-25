"""
Templates and parts used to create user agents of current browsers.
"""

from object_mother_pattern.models._random import choice, randint

# Browsers freeze parts of these tokens on purpose: Windows 11 reports 10.0, and macOS reports 10_15_7 or 10.15.
_DESKTOPS = (
    'Windows NT 10.0; Win64; x64',
    'Macintosh; Intel Mac OS X 10_15_7',
    'X11; Linux x86_64',
    'X11; CrOS x86_64 14541.0.0',
)
_FIREFOX_DESKTOPS = (
    'Windows NT 10.0; Win64; x64',
    'Macintosh; Intel Mac OS X 10.15',
    'X11; Linux x86_64',
    'X11; Ubuntu; Linux x86_64',
    'X11; Fedora; Linux x86_64',
)
_ANDROID_DEVICES = (
    'K',
    'Pixel 7',
    'Pixel 8',
    'Pixel 8 Pro',
    'Pixel 9',
    'SM-A546B',
    'SM-G991B',
    'SM-S918B',
    'SM-S928B',
    'moto g84 5G',
    'CPH2581',
    '23127PN0CG',
)
_SAMSUNG_DEVICES = ('SM-A346B', 'SM-A546B', 'SM-G991B', 'SM-S911B', 'SM-S918B', 'SM-S928B', 'SM-X710')
_IOS_DEVICES = ('iPhone; CPU iPhone OS', 'iPad; CPU OS')

_BLINK = 'AppleWebKit/537.36 (KHTML, like Gecko)'
_WEBKIT = 'AppleWebKit/605.1.15 (KHTML, like Gecko)'
_CHROME = 'Chrome/{chrome}.0.0.0'
_MAC = 'Macintosh; Intel Mac OS X 10_15_7'
_WINDOWS = 'Windows NT 10.0; Win64; x64'

_USER_AGENTS = (
    # Desktop browsers
    f'Mozilla/5.0 ({{desktop}}) {_BLINK} {_CHROME} Safari/537.36',
    f'Mozilla/5.0 ({_WINDOWS}) {_BLINK} {_CHROME} Safari/537.36 Edg/{{chrome}}.0.0.0',
    f'Mozilla/5.0 ({_MAC}) {_BLINK} {_CHROME} Safari/537.36 Edg/{{chrome}}.0.0.0',
    f'Mozilla/5.0 ({{desktop}}) {_BLINK} {_CHROME} Safari/537.36 OPR/{{opera}}.0.0.0',
    f'Mozilla/5.0 ({{desktop}}) {_BLINK} {_CHROME} Safari/537.36 Vivaldi/{{vivaldi}}',
    'Mozilla/5.0 ({firefox_desktop}; rv:{firefox}.0) Gecko/20100101 Firefox/{firefox}.0',
    f'Mozilla/5.0 ({_MAC}) {_WEBKIT} Version/{{safari}} Safari/605.1.15',
    # Android browsers
    f'Mozilla/5.0 (Linux; Android {{android}}; {{android_device}}) {_BLINK} {_CHROME} Mobile Safari/537.36',
    f'Mozilla/5.0 (Linux; Android {{android}}; {{android_device}}) {_BLINK} {_CHROME} Mobile Safari/537.36 EdgA/{{chrome}}.0.0.0',  # noqa: E501
    f'Mozilla/5.0 (Linux; Android {{android}}; {{android_device}}) {_BLINK} {_CHROME} Mobile Safari/537.36 OPR/{{opera_mobile}}.0.0.0',  # noqa: E501
    f'Mozilla/5.0 (Linux; Android {{android}}; {{samsung_device}}) {_BLINK} SamsungBrowser/{{samsung}}.0 {_CHROME} Mobile Safari/537.36',  # noqa: E501
    f'Mozilla/5.0 (Linux; Android {{android}}; {{android_device}}; wv) {_BLINK} Version/4.0 {_CHROME} Mobile Safari/537.36',  # noqa: E501
    'Mozilla/5.0 (Android {android}; Mobile; rv:{firefox}.0) Gecko/{firefox}.0 Firefox/{firefox}.0',
    # iOS browsers, which all use the engine of Safari
    f'Mozilla/5.0 ({{ios_device}} {{ios}} like Mac OS X) {_WEBKIT} Version/{{safari}} Mobile/15E148 Safari/604.1',
    f'Mozilla/5.0 ({{ios_device}} {{ios}} like Mac OS X) {_WEBKIT} CriOS/{{chrome}}.0.0.0 Mobile/15E148 Safari/604.1',
    f'Mozilla/5.0 ({{ios_device}} {{ios}} like Mac OS X) {_WEBKIT} FxiOS/{{firefox}}.0 Mobile/15E148 Safari/605.1.15',
    f'Mozilla/5.0 ({{ios_device}} {{ios}} like Mac OS X) {_WEBKIT} Version/{{safari}} EdgiOS/{{chrome}}.0.0.0 Mobile/15E148 Safari/604.1',  # noqa: E501
)


def create_browser_user_agent() -> str:
    """
    Create the user agent of a random desktop, Android or iOS browser.

    Returns:
        str: Complete user agent.
    """
    chrome = randint(a=120, b=140)  # noqa: S311
    ios_major, ios_minor = randint(a=16, b=18), randint(a=0, b=6)  # noqa: S311

    return choice(seq=_USER_AGENTS).format(  # noqa: S311
        android=randint(a=10, b=15),  # noqa: S311
        android_device=choice(seq=_ANDROID_DEVICES),  # noqa: S311
        chrome=chrome,
        desktop=choice(seq=_DESKTOPS),  # noqa: S311
        firefox=randint(a=115, b=140),  # noqa: S311
        firefox_desktop=choice(seq=_FIREFOX_DESKTOPS),  # noqa: S311
        ios=f'{ios_major}_{ios_minor}',
        ios_device=choice(seq=_IOS_DEVICES),  # noqa: S311
        # Opera for desktop follows the Chrome version with a distance of about 15 versions.
        opera=chrome - 15,
        opera_mobile=randint(a=80, b=90),  # noqa: S311
        safari=f'{ios_major}.{ios_minor}',
        samsung=randint(a=23, b=28),  # noqa: S311
        samsung_device=choice(seq=_SAMSUNG_DEVICES),  # noqa: S311
        vivaldi=f'{randint(a=6, b=7)}.{randint(a=0, b=6)}',  # noqa: S311
    )
