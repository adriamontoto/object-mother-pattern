# Internet Mothers

Internet mothers generate web, network, and protocol-shaped test data.

## Imports

```python
from object_mother_pattern.mothers.internet import (
    DomainMother,
    EmailAddressMother,
    HttpMethodMother,
    HttpStatusCodeMother,
    HttpsUrlMother,
    PortMother,
)
```

## URLs, Hosts, And Domains

| Mother | Typical Uses |
| --- | --- |
| `UrlMother` | General URL values. |
| `HttpUrlMother` | HTTP-only URL values. |
| `HttpsUrlMother` | HTTPS-only URL values. |
| `HttpHttpsUrlMother` | HTTP or HTTPS URL values. |
| `HostMother` | Host values. |
| `DomainMother` | Domain values. |

| Mother | Helpers |
| --- | --- |
| `UrlMother` | `with_scheme()`, `with_domain()`, `with_ipv4_address()`, `with_ipv6_address()`, `with_query()`, `with_fragment()`, `with_query_and_fragment()` |
| `HostMother` | `domain()`, `ipv4_address()`, `ipv6_address()` |
| `DomainMother` | `of_length()`, `rfc_create()` |

## HTTP Methods And Status Codes

| Mother | Typical Uses |
| --- | --- |
| `HttpMethodMother` | Supported, case-sensitive HTTP request methods. |
| `HttpStatusCodeMother` | HTTP response status codes from 100 through 599, with helpers per response class and every registered code. |

`HttpMethodMother` has one helper per method: `connect()`, `delete()`, `get()`, `head()`, `options()`, `patch()`, `post()`, `put()`, `query()`, `trace()`.

`HttpStatusCodeMother` has one helper per response class, which returns a random code of that class, and one helper per code:

| Class helper | Code helpers |
| --- | --- |
| `informational()` | `continue_()` (100), `switching_protocols()` (101), `processing()` (102), `early_hints()` (103), `upload_resumption_supported()` (104) |
| `successful()` | `ok()` (200), `created()` (201), `accepted()` (202), `non_authoritative_information()` (203), `no_content()` (204), `reset_content()` (205), `partial_content()` (206), `multi_status()` (207), `already_reported()` (208), `im_used()` (226) |
| `redirection()` | `multiple_choices()` (300), `moved_permanently()` (301), `found()` (302), `see_other()` (303), `not_modified()` (304), `use_proxy()` (305), `unused()` (306), `temporary_redirect()` (307), `permanent_redirect()` (308) |
| `client_error()` | `bad_request()` (400), `unauthorized()` (401), `payment_required()` (402), `forbidden()` (403), `not_found()` (404), `method_not_allowed()` (405), `not_acceptable()` (406), `proxy_authentication_required()` (407), `request_timeout()` (408), `conflict()` (409), `gone()` (410), `length_required()` (411), `precondition_failed()` (412), `content_too_large()` (413), `uri_too_long()` (414), `unsupported_media_type()` (415), `range_not_satisfiable()` (416), `expectation_failed()` (417), `im_a_teapot()` (418), `misdirected_request()` (421), `unprocessable_content()` (422), `locked()` (423), `failed_dependency()` (424), `too_early()` (425), `upgrade_required()` (426), `precondition_required()` (428), `too_many_requests()` (429), `request_header_fields_too_large()` (431), `unavailable_for_legal_reasons()` (451) |
| `server_error()` | `internal_server_error()` (500), `not_implemented()` (501), `bad_gateway()` (502), `service_unavailable()` (503), `gateway_timeout()` (504), `http_version_not_supported()` (505), `variant_also_negotiates()` (506), `insufficient_storage()` (507), `loop_detected()` (508), `not_extended()` (510), `network_authentication_required()` (511) |

## Addresses, Networks, And Ports

| Mother | Typical Uses |
| --- | --- |
| `IpAddressMother` | IPv4 or IPv6 address values. |
| `Ipv4AddressMother` | IPv4 address values. |
| `Ipv6AddressMother` | IPv6 address values. |
| `IpNetworkMother` | IPv4 or IPv6 network values. |
| `Ipv4NetworkMother` | IPv4 network values. |
| `Ipv6NetworkMother` | IPv6 network values. |
| `MacAddressMother` | MAC address values in supported formats. |
| `PortMother` | Valid port numbers. |

| Mother | Helpers |
| --- | --- |
| `Ipv4AddressMother` | `public()`, `private()`, `unspecified()` (`0.0.0.0`), `loopback()` (`127.0.0.1`), `broadcast()` (`255.255.255.255`) |
| `Ipv6AddressMother` | `unspecified()` (`::`), `loopback()` (`::1`) |
| `MacAddressMother` | `lowercase()`, `uppercase()`, `mixed()`, `raw_format()`, `universal_format()`, `windows_format()`, `cisco_format()`, `space_format()`, `null()` (`00:00:00:00:00:00`), `broadcast()` (`FF:FF:FF:FF:FF:FF`) |

`PortMother` has one helper per known port: `ftp_data()` (20), `ftp_control()` (21), `ssh()` (22), `telnet()` (23), `smtp()` (25), `dns()` (53), `dhcp_server()` (67), `dhcp_client()` (68), `http()` (80), `pop3()` (110), `ntp()` (123), `imap()` (143), `snmp_monitor()` (161), `snmp_trap()` (162), `ldap()` (389), `https()` (443), `doh()` (443), `smtps()` (465), `imaps()` (993), `pop3s()` (995), `openvpn()` (1194), `microsoft_sql_server()` (1433), `oracle()` (1521), `mysql()` (3306), `mariadb()` (3306), `rdp()` (3389), `postgresql()` (5432), `redis()` (6379), `minecraft()` (25565), `mongodb()` (27017), `wireguard()` (51820).

## Keys, Slugs, And Metadata

| Mother | Typical Uses |
| --- | --- |
| `KeyMother` | Generic key strings. |
| `SnakeCaseKeyMother` | snake_case key strings. |
| `KebabCaseKeyMother` | kebab-case key strings. |
| `SlugMother` | Slug strings. |
| `EmailAddressMother` | Email address strings. |
| `ImeiMother` | IMEI values. |
| `AwsCloudRegionMother` | AWS region identifiers. |
| `UserAgentMother` | User-agent strings of current desktop, Android, and iOS browsers. |
| `MediaTypeMother` | Common media types such as `application/json`; `with_parameters()` adds a `charset`. |
| `SemanticVersionMother` | `major.minor.patch` versions such as `4.12.7`, up to `255.255.255`; `major`, `minor` and `patch` can be fixed. |

| Mother | Helpers |
| --- | --- |
| `KeyMother` | `of_length()`, `snake_case()`, `kebab_case()` |
| `SnakeCaseKeyMother`, `KebabCaseKeyMother`, `SlugMother`, `UserAgentMother` | `of_length()` |
| `EmailAddressMother` | `of_length()`, `rfc_create()` |
| `MediaTypeMother` | `with_parameters()` |

Every internet mother also has `invalid_value()`.
