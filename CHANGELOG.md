# CHANGELOG

<!-- version list -->

## v3.17.1 (2026-12-26)

### 🐛 Bug Fixes

- Update package versions and remove deprecated constraints
  ([`5b7a92f`](https://github.com/adriamontoto/object-mother-pattern/commit/5b7a92fc9cd7f8ea71cdee27294655d9662556c3))

## v3.17.0 (2026-12-25)

### 🐛 Bug Fixes

- Update dependencies and remove deprecated packages
  ([`33a5c21`](https://github.com/adriamontoto/object-mother-pattern/commit/33a5c2106c78091053bbd14e1dd887cea234240a))

- **internet**: Raise a clear error for impossible DomainMother constraints
  ([`3eaa282`](https://github.com/adriamontoto/object-mother-pattern/commit/3eaa282beb238d6d50baf25fefa835345a886d07))

- **internet**: Return normalized lines from the content list loaders
  ([`3460f97`](https://github.com/adriamontoto/object-mother-pattern/commit/3460f97aed654da66742351cdfff9556c049e36b))

- **models**: Exclude accepted types from BaseMother invalid_type
  ([`7528ad5`](https://github.com/adriamontoto/object-mother-pattern/commit/7528ad5c5ffaeb50bdf7fad1eee9f5ad33b1c471))

- **money**: Generate valid control digits for Spanish IBANs
  ([`23fdfa4`](https://github.com/adriamontoto/object-mother-pattern/commit/23fdfa4a32bd8869d5901947e07f5c42d0b5eefe))

- **money**: Guard unknown brands in CreditCardMother with assert_never
  ([`689eeaa`](https://github.com/adriamontoto/object-mother-pattern/commit/689eeaa7b84517288bb27b5267cb5e6818ea0c6e))

### 📦 Build System

- Bump filelock from 4.2.4 to 4.3.0
  ([#169](https://github.com/adriamontoto/object-mother-pattern/pull/169),
  [`9c91547`](https://github.com/adriamontoto/object-mother-pattern/commit/9c9154770cf42f994476447adadb7efe8ce48590))

- Bump the uv-minor-patch group across 1 directory with 5 updates
  ([#168](https://github.com/adriamontoto/object-mother-pattern/pull/168),
  [`540f5e4`](https://github.com/adriamontoto/object-mother-pattern/commit/540f5e41ef8f46093da1947cf0f6f9263a9a064b))

- Bump types-python-dateutil from 2.9.0.20261021 to 2.9.0.20261029
  ([#164](https://github.com/adriamontoto/object-mother-pattern/pull/164),
  [`559fda3`](https://github.com/adriamontoto/object-mother-pattern/commit/559fda33ceba424e9b2082b19ab7d82270d593a7))

- Use ty instead of mypy
  ([`c877164`](https://github.com/adriamontoto/object-mother-pattern/commit/c877164c1601ee639ab4a84ededac300e2097b2c))

### 🧹 Chores

- Update content lists ([#166](https://github.com/adriamontoto/object-mother-pattern/pull/166),
  [`f17f118`](https://github.com/adriamontoto/object-mother-pattern/commit/f17f118995c01e6d50465e5b4054cc1d58131a65))

- Update content lists ([#162](https://github.com/adriamontoto/object-mother-pattern/pull/162),
  [`911eeff`](https://github.com/adriamontoto/object-mother-pattern/commit/911eeffce0da2c429010acb81017cb44ed3bbede))

### 🤖 Continuous Integration

- Bump actions/download-artifact from 5.0.0 to 8.0.2
  ([#158](https://github.com/adriamontoto/object-mother-pattern/pull/158),
  [`998e6b4`](https://github.com/adriamontoto/object-mother-pattern/commit/998e6b4ab0f30692d8994f22e1904dd5c122a131))

- Bump actions/upload-artifact from 4.6.2 to 7.0.2
  ([#159](https://github.com/adriamontoto/object-mother-pattern/pull/159),
  [`faa6d51`](https://github.com/adriamontoto/object-mother-pattern/commit/faa6d5128493e9a1098653823959f79c92270247))

- Bump https://github.com/commitizen-tools/commitizen from v4.7.1 to 4.19.4
  ([#167](https://github.com/adriamontoto/object-mother-pattern/pull/167),
  [`99ab45f`](https://github.com/adriamontoto/object-mother-pattern/commit/99ab45f81bade55531f206eee185c6431c44c69b))

- Bump https://github.com/gitleaks/gitleaks from v8.27.0 to 8.30.1
  ([#154](https://github.com/adriamontoto/object-mother-pattern/pull/154),
  [`834b67b`](https://github.com/adriamontoto/object-mother-pattern/commit/834b67bc46e6afc10c20aefe802fbfc8036115c3))

- Bump https://github.com/pre-commit/pre-commit-hooks from v5.0.0 to 6.0.0
  ([#155](https://github.com/adriamontoto/object-mother-pattern/pull/155),
  [`ceb09fa`](https://github.com/adriamontoto/object-mother-pattern/commit/ceb09fa0922d97f57170f5f1e1691acb452c0aa8))

- Bump peter-evans/create-pull-request from 7.0.11 to 8.1.1
  ([#148](https://github.com/adriamontoto/object-mother-pattern/pull/148),
  [`171b857`](https://github.com/adriamontoto/object-mother-pattern/commit/171b857dd894ba7d9f2a15a48261f286c37dbc84))

- Bump py-cov-action/python-coverage-comment-action from 3.37 to 4.5
  ([#160](https://github.com/adriamontoto/object-mother-pattern/pull/160),
  [`c71f96b`](https://github.com/adriamontoto/object-mother-pattern/commit/c71f96bfbae98db9340ffcdf3d73a9057989fc08))

- Bump the actions-minor-patch group across 1 directory with 4 updates
  ([#157](https://github.com/adriamontoto/object-mother-pattern/pull/157),
  [`0da1317`](https://github.com/adriamontoto/object-mother-pattern/commit/0da131757e494d6f48f56c816078a84b7b665deb))

- Commits do not trigger a release by themselves
  ([`8355602`](https://github.com/adriamontoto/object-mother-pattern/commit/835560220281f18ba3f50fda7cc684f031eadfb7))

### 📚 Documentation

- Align docstrings and documentation with value-object-pattern
  ([`db5753f`](https://github.com/adriamontoto/object-mother-pattern/commit/db5753f9b7882a81f3ddfbb15e2eb770ea4d3b00))

- Update the agent skill for Python 3.15 and new mothers
  ([`552dfd3`](https://github.com/adriamontoto/object-mother-pattern/commit/552dfd3d250a344c342e56c94d4b016b6f6e1d8c))

### ✨ Features

- Implement UnionMother to combine several mothers
  ([`efd17c7`](https://github.com/adriamontoto/object-mother-pattern/commit/efd17c70932ac4f4d7686026a24cee50aa72f858))

- Make object mothers predictible
  ([`a289d95`](https://github.com/adriamontoto/object-mother-pattern/commit/a289d9571c3a4238c29e1ea179796b76935dd202))

- **dates**: Implement CronExpressionMother
  ([`343e4e4`](https://github.com/adriamontoto/object-mother-pattern/commit/343e4e4c0042e2918a21f3f6f4943d58576bb1ce))

- **dates**: Implement TimeMother, StringTimeMother and DurationMother
  ([`5958866`](https://github.com/adriamontoto/object-mother-pattern/commit/59588660621fc0cf53fc66dc5d8ae578ca85bb5c))

- **identifiers**: Implement Spanish PhoneNumberMother
  ([`6463276`](https://github.com/adriamontoto/object-mother-pattern/commit/6463276113f6b9b9c4d73535e2c343fb8ddf580b))

- **identifiers**: Implement Spanish vehicle plate mothers
  ([`713ede6`](https://github.com/adriamontoto/object-mother-pattern/commit/713ede6e3dbceb4a3e8915e1d949bf7489068e09))

- **identifiers**: Implement UlidMother
  ([`0e1cbd9`](https://github.com/adriamontoto/object-mother-pattern/commit/0e1cbd90f943ccde5c023de88aa3ca2e8f42d399))

- **identifiers**: Implement world identifier mothers
  ([`e2e6c14`](https://github.com/adriamontoto/object-mother-pattern/commit/e2e6c14aeac657eab8ab5b1b8b838a5d2f01ef35))

- **internet**: Implement HttpMethodMother
  ([`efaf5fb`](https://github.com/adriamontoto/object-mother-pattern/commit/efaf5fbb46c6bb6a1a752c0ba71a4dd6cc6e4cea))

- **internet**: Implement HttpStatusCodeMother
  ([`8ca098d`](https://github.com/adriamontoto/object-mother-pattern/commit/8ca098d0a2ed4f95ae8781280170734ad5fb94bc))

- **internet**: Implement MediaTypeMother and SemanticVersionMother
  ([`fa32cfe`](https://github.com/adriamontoto/object-mother-pattern/commit/fa32cfe4044365c08fa0aaf4c98fa6f6afb675f5))

- **internet**: Implement SnakeCaseKeyMother and KebabCaseKeyMother
  ([`323b6a4`](https://github.com/adriamontoto/object-mother-pattern/commit/323b6a46f285e0d7060f3c9c6aac689504aeb18c))

- **money**: Implement CurrencyCodeMother
  ([`6b4901c`](https://github.com/adriamontoto/object-mother-pattern/commit/6b4901cfddd3b016b718a3f458415d0635911850))

### 🚀 Performance Improvements

- Replace Faker with the standard library in the mothers
  ([`cbb3568`](https://github.com/adriamontoto/object-mother-pattern/commit/cbb3568244844880db5dea34dc8fa6725bc136f9))

### 🔨 Refactoring

- Use value objects to validate the mothers parameters
  ([`6f93713`](https://github.com/adriamontoto/object-mother-pattern/commit/6f93713f304ae60009d5b0fe2ef73f81c84855f1))

- **dates**: Replace python-dateutil with standard-library year shifts
  ([`991ef58`](https://github.com/adriamontoto/object-mother-pattern/commit/991ef587939b89344b1c36fc9017055bd4be18b1))

### 🧪 Testing

- Remove docstrings from tests
  ([`60a4a8e`](https://github.com/adriamontoto/object-mother-pattern/commit/60a4a8e34e68745af7aec1f2f92fedcd166e9c15))

- Split combined tests and match complete error messages
  ([`9e0e678`](https://github.com/adriamontoto/object-mother-pattern/commit/9e0e6789c19af6947224087bd8e94e0ac1520077))

- Unify test names across mothers
  ([`f3f9d48`](https://github.com/adriamontoto/object-mother-pattern/commit/f3f9d48219e0347456809c9e5e2b6441f24070a3))

## v3.16.1 (2026-11-06)

### 🐛 Bug Fixes

- Declare typing-extensions for Python 3.11
  ([`43fb7ca`](https://github.com/adriamontoto/object-mother-pattern/commit/43fb7ca9cfca89db7c177a8eacbc26d542b36abf))

### 📦 Build System

- Bump to python3.15
  ([`bc08ed1`](https://github.com/adriamontoto/object-mother-pattern/commit/bc08ed194c6cf1cade1ada6161d6842ebf98c7ac))

- Harden uv execution
  ([`253b610`](https://github.com/adriamontoto/object-mother-pattern/commit/253b6106d1b7b66bd0927938534e72d9e9e833d0))

### 🧹 Chores

- Update content lists ([#153](https://github.com/adriamontoto/object-mother-pattern/pull/153),
  [`1cf8904`](https://github.com/adriamontoto/object-mother-pattern/commit/1cf8904cd51ee227294892ec0dd11f71b889654b))

### 🤖 Continuous Integration

- Harden dependabot configuration
  ([`80db409`](https://github.com/adriamontoto/object-mother-pattern/commit/80db409fe6a7a4bf62efb934cbba8482e6383a98))

- Improve make file install command
  ([`b3fa32e`](https://github.com/adriamontoto/object-mother-pattern/commit/b3fa32ebe69b26876b6e00b5c75e93af77197d52))

- Update those commit types that create a new version
  ([`e988992`](https://github.com/adriamontoto/object-mother-pattern/commit/e988992563dfc03ee4980e13e848d06e3e016a89))

### 📚 Documentation

- **ci**: Correct generated changelog release spacing
  ([`ca366fd`](https://github.com/adriamontoto/object-mother-pattern/commit/ca366fd4a2a2b44b765bfec5b9b544489337d422))

## v3.16.0 (2026-07-18)

### 🐛 Bug Fixes

- Ensure IPv6 URLs are correctly formatted with brackets
  ([`4159a06`](https://github.com/adriamontoto/object-mother-pattern/commit/4159a0686584847a49018ab2813d36334a497998))

### ✨ Features

- Implement StringMother hexadecimal, base16, base32, base36, base56, and base58 methods
  ([`e630bad`](https://github.com/adriamontoto/object-mother-pattern/commit/e630bade21b762f8ebbca3a1f32b85239ecaf284))


## v3.15.0 (2026-07-17)

### 🧹 Chores

- Add project skills
  ([`85aff51`](https://github.com/adriamontoto/object-mother-pattern/commit/85aff5112ef3f79dc73e385ad8afc30aa700de0d))

### ✨ Features

- Implement base64 method in StringMother for generating random padded Base64 strings
  ([`f44bcbe`](https://github.com/adriamontoto/object-mother-pattern/commit/f44bcbea7d62d5c7fe21929737ad5b9952faf9ca))

## v3.14.0 (2026-06-17)

### ✨ Features

- Implement object mother pattern skill for AI agents
  ([`9ab18f8`](https://github.com/adriamontoto/object-mother-pattern/commit/9ab18f8401af8efcbb01dc1a6093bc9ed99a12fc))

## v3.13.1 (2026-06-17)

### 🐛 Bug Fixes

- Use importlib.resources to read resource files
  ([`3f39c5a`](https://github.com/adriamontoto/object-mother-pattern/commit/3f39c5ae6a9cdd6b2021e166cceb32aa0bccb2df))

## v3.13.0 (2026-05-21)

### 📦 Build System

- Update value-object-pattern to 1.28.0
  ([`7fbafef`](https://github.com/adriamontoto/object-mother-pattern/commit/7fbafef05e0c8be6461007ebc3749b03b725a075))

- Update value-object-pattern to 1.29.2
  ([`ba03f6a`](https://github.com/adriamontoto/object-mother-pattern/commit/ba03f6a74046c988c192b6ae1f50aef5fbe547f9))

### ✨ Features

- Implement even and odd methods in IntegerMother
  ([`891e976`](https://github.com/adriamontoto/object-mother-pattern/commit/891e976cabb9b28697e13c42f3b053351ffbf4d8))

- Implement host object mother
  ([`f86940a`](https://github.com/adriamontoto/object-mother-pattern/commit/f86940adb83da298e938bd8578819879ca7c8114))

- Implement http adn https URL mothers
  ([`3bd94f2`](https://github.com/adriamontoto/object-mother-pattern/commit/3bd94f29c7d8fe06bae0f30705a16c07843313d2))

- Implement IMEI mother
  ([`1eea231`](https://github.com/adriamontoto/object-mother-pattern/commit/1eea23144d1682ec9ea641476f21e9886010c05a))

- Implement NUSS Number mother
  ([`0b20803`](https://github.com/adriamontoto/object-mother-pattern/commit/0b20803d25cb28eb77aa284be028480b0a06850c))

- Implement passport object mother for Spain
  ([`93cc615`](https://github.com/adriamontoto/object-mother-pattern/commit/93cc61598d3ef3b69630bfc44988e83d160e8f72))

- Implement spanish NIF object mother
  ([`626a572`](https://github.com/adriamontoto/object-mother-pattern/commit/626a572aec11fbda0247ef7299027e87d06104d2))

- Implement StringMother.pascal_case method
  ([`318db0d`](https://github.com/adriamontoto/object-mother-pattern/commit/318db0dd50667365b9c5a7386bfed3fd6f9500ef))

- Implement uri object mother
  ([`efd4523`](https://github.com/adriamontoto/object-mother-pattern/commit/efd4523eef0bee84c63f734b717989527c2b6fe0))

- Implement url mother
  ([`28a6b65`](https://github.com/adriamontoto/object-mother-pattern/commit/28a6b6528134b2e37ab3398a3f345067ecebed9b))

## v3.12.0 (2026-05-20)

### 🧹 Chores

- Update content lists ([#147](https://github.com/adriamontoto/object-mother-pattern/pull/147),
  [`2f0fbb9`](https://github.com/adriamontoto/object-mother-pattern/commit/2f0fbb95fa75b4d287728e9663805afb4f44886a))

### ✨ Features

- Implement dictionary object mother
  ([`7f6e1d0`](https://github.com/adriamontoto/object-mother-pattern/commit/7f6e1d077844d1fc145e5c61869a01cf1ac9b8f6))

- Implement email address mother
  ([`4dbbf91`](https://github.com/adriamontoto/object-mother-pattern/commit/4dbbf91b0205b5c084f669cb6587ab5b77b52e41))

- Implement email mothers
  ([`d7a0e2f`](https://github.com/adriamontoto/object-mother-pattern/commit/d7a0e2fbee0c89c45f6fd8935f328abedbdb67d7))

- Implement kebab_case, camel_case, snake_case, and screaming_snake_case methods to StringMother
  ([`b32a64c`](https://github.com/adriamontoto/object-mother-pattern/commit/b32a64ceb82527b3f2487f2a15b1f53e30e6b077))

- Implement list mother
  ([`447ee35`](https://github.com/adriamontoto/object-mother-pattern/commit/447ee35819e3873262f2099168d751c4abb97101))

## v3.11.0 (2026-02-26)

### 🧹 Chores

- Update content lists ([#134](https://github.com/adriamontoto/object-mother-pattern/pull/134),
  [`0f40ac6`](https://github.com/adriamontoto/object-mother-pattern/commit/0f40ac6cb1e8c5baefd898636f5d970790749c19))

- Update content lists ([#128](https://github.com/adriamontoto/object-mother-pattern/pull/128),
  [`97a8c63`](https://github.com/adriamontoto/object-mother-pattern/commit/97a8c63a60c351855d4cffb975cd5ad15774242c))

- Update content lists ([#122](https://github.com/adriamontoto/object-mother-pattern/pull/122),
  [`3ae15be`](https://github.com/adriamontoto/object-mother-pattern/commit/3ae15be0bc5fc1520d07ed3e9b69cdf250bac0e2))

### ✨ Features

- **internet**: Implement KeyMother and SlugMother classes for generating random keys and slugs
  ([`b5443e8`](https://github.com/adriamontoto/object-mother-pattern/commit/b5443e8f78c33e4d1a597f5e3667efb804ce5da7))

- **update-lists**: If no word list retrieval raise a runtime error
  ([`d472e89`](https://github.com/adriamontoto/object-mother-pattern/commit/d472e890cd1f60188d8ec0dd3a8124a929b1020c))

- **update-lists**: If there is not list updates do not update files
  ([`9669cda`](https://github.com/adriamontoto/object-mother-pattern/commit/9669cda8b157248ae68ce1d79dfb1dfe4fd11881))

## v3.10.0 (2025-12-09)

### ✨ Features

- Add IpNetworkMother and corresponding tests for IP network generation
  ([`0c7d51b`](https://github.com/adriamontoto/object-mother-pattern/commit/0c7d51bc2135539baf1070bdb86fea6f6a9ab98d))

## v3.9.0 (2025-12-09)

### ✨ Features

- Align FloatMother API with IntegerMother API
  ([`9cacaf0`](https://github.com/adriamontoto/object-mother-pattern/commit/9cacaf0c1968948c90b31b1c2044add73dfcdd1b))

## v3.8.0 (2025-12-09)

### ✨ Features

- Implement UuidV6Mother, UuidV7Mother and UuidV8Mother
  ([`e5859f7`](https://github.com/adriamontoto/object-mother-pattern/commit/e5859f75d938614a4889238a89873c3790a6224d))

## v3.7.0 (2025-12-08)

### ✨ Features

- Support python 3.14
  ([`dc02a53`](https://github.com/adriamontoto/object-mother-pattern/commit/dc02a53f4755e5a1fa036dd284e81fd2a4ce10c0))

## v3.6.0 (2025-09-10)

### ✨ Features

- Implement exclude parameter to create method in EnumerationMother for filtering values
  ([`6b001d4`](https://github.com/adriamontoto/object-mother-pattern/commit/6b001d440f7616bd98b58b351f11f9bc999f599a))

## v3.5.1 (2025-08-26)

### 🐛 Bug Fixes

- Rename allow_versions to exclude_versions in UUID mothers
  ([`7833c8c`](https://github.com/adriamontoto/object-mother-pattern/commit/7833c8c6404facfa5022c5256ce924c900dd68f2))

## v3.5.0 (2025-08-26)

### ✨ Features

- Implement v1, v3, v5 uuid mothers and string representations
  ([`036ce5e`](https://github.com/adriamontoto/object-mother-pattern/commit/036ce5e699c0f23befe5f720d486a5c5056e0756))

## v3.4.1 (2025-08-26)

### 🐛 Bug Fixes

- Ensure generated user agent has no trailing spaces
  ([`1133db7`](https://github.com/adriamontoto/object-mother-pattern/commit/1133db75ff3cb1a96e603d5ebb946606f9493787))

## v3.4.0 (2025-08-26)

### ✨ Features

- **internet**: Implement ip address mother
  ([`a04512a`](https://github.com/adriamontoto/object-mother-pattern/commit/a04512a1afabe733a03348a6d2a8ad4b91be08d3))

- **internet**: Implement user agent mother
  ([`db4b267`](https://github.com/adriamontoto/object-mother-pattern/commit/db4b26790eec24a1b239c053cd01f5024c680312))

## v3.3.1 (2025-08-25)

### 🐛 Bug Fixes

- Ensure mother_type is a class before checking for ValueObject subclass
  ([`a7bd44e`](https://github.com/adriamontoto/object-mother-pattern/commit/a7bd44eac23eec9b81491b7496ffbcedf853b3e1))

## v3.3.0 (2025-08-25)

### ✨ Features

- Implement RFC-compliant domain generation
  ([`9d17348`](https://github.com/adriamontoto/object-mother-pattern/commit/9d17348182e3afd0eaea2c0c081eb55b5d17bffe))

- Integrate value-object library for obtaining value object primitive type
  ([`79292c9`](https://github.com/adriamontoto/object-mother-pattern/commit/79292c9a9e7b589d3d65fb433a806f633afc1a84))

## v3.2.0 (2025-08-03)

### ✨ Features

- Implement UUID v4 and String UUID v4 mothers
  ([`7768bad`](https://github.com/adriamontoto/object-mother-pattern/commit/7768badd7f494a4c2e1d1fea9be78ddcddf71d52))

## v3.1.1 (2025-06-30)

### 🐛 Bug Fixes

- Accept GenericAliases as BaseMother type
  ([`0d429fa`](https://github.com/adriamontoto/object-mother-pattern/commit/0d429fa6e64e458906ed6fb4f391b1131c54795c))

## v3.1.0 (2025-06-28)

### ✨ Features

- Implement length in StringMother.invalid_value
  ([`786b202`](https://github.com/adriamontoto/object-mother-pattern/commit/786b202f5bc6be0ba8c36307a955088d685c0626))

- Override FloatMother invalid type to remove integer as well
  ([`515da32`](https://github.com/adriamontoto/object-mother-pattern/commit/515da321d72324dfbc73454105a8180c1c97650c))

## v3.0.0 (2025-06-21)

### ✨ Features

- Move models folder and its imports
  ([`d5e7140`](https://github.com/adriamontoto/object-mother-pattern/commit/d5e71408918cb07c12fa557b71d878a3e03832ef))

## v2.1.1 (2025-06-21)

### 🐛 Bug Fixes

- Improve base mother create method type
  ([`d3cbcf3`](https://github.com/adriamontoto/object-mother-pattern/commit/d3cbcf34cd699b9f521cc2a221094cf74f76237c))

## v2.1.0 (2025-06-21)

### 🐛 Bug Fixes

- Add noqa statement to discard warnings
  ([`7a525c0`](https://github.com/adriamontoto/object-mother-pattern/commit/7a525c0dc6ec513edfd81e0b7e57954ba3fae1e0))

### ✨ Features

- Implement timezone object mother
  ([`0794635`](https://github.com/adriamontoto/object-mother-pattern/commit/07946352cd01d471137685e0b78470ae92739965))

## v2.0.0 (2025-06-16)

### 📦 Build System

- Remove pyproject extra space
  ([`7333621`](https://github.com/adriamontoto/object-mother-pattern/commit/7333621e659023409608a59be604dadf900e452c))

### ✨ Features

- Rework how enumeration works, now you have to create a new class of type Enum
  ([`49dd756`](https://github.com/adriamontoto/object-mother-pattern/commit/49dd75634db4b0480c1563679f239d7eff3e7150))

## v1.1.0 (2025-06-16)

### ✨ Features

- Remove type attribute from child mothers
  ([`6c97765`](https://github.com/adriamontoto/object-mother-pattern/commit/6c97765bf3b4d7dc41337e5dc89b90d73bd92d58))

## v1.0.0 (2025-06-09)

### ✨ Features

- Unify cases between mothers ([#56](https://github.com/adriamontoto/object-mother-pattern/pull/56),
  [`f5b58ff`](https://github.com/adriamontoto/object-mother-pattern/commit/f5b58ff0fe311907eeba7909b061509ed2e8bc76))

## v0.4.1 (2025-06-09)

### 🐛 Bug Fixes

- Remove those vales that has length 0
  ([`799c488`](https://github.com/adriamontoto/object-mother-pattern/commit/799c4889dec2db930b91a57ab0f5dffeea84bd18))

## v0.4.0 (2025-06-09)

### ✨ Features

- **internet**: Implement domain mother
  ([#55](https://github.com/adriamontoto/object-mother-pattern/pull/55),
  [`dc8145e`](https://github.com/adriamontoto/object-mother-pattern/commit/dc8145eafaead747edcfa1f9186acb687f9cc48e))

## v0.3.3 (2025-06-08)

### 📦 Build System

- Remove tests from the build process
  ([`57aa91a`](https://github.com/adriamontoto/object-mother-pattern/commit/57aa91a059f90245223c24b6395a19693132e807))

## v0.3.2 (2025-06-08)

### 📦 Build System

- Use uv tool to create venv and install dependencies
  ([`e87e725`](https://github.com/adriamontoto/object-mother-pattern/commit/e87e725b2dceacb1fd2fe07ae02117c9d53fc1b9))

## v0.3.1 (2025-06-08)

### 📦 Build System

- Remove requirements files to only use pyproject
  ([`fc4f877`](https://github.com/adriamontoto/object-mother-pattern/commit/fc4f877f12f5526ed65f88715d701db0eae88bf9))

## v0.3.0 (2025-06-07)

### ✨ Features

- Implement text mother ([#52](https://github.com/adriamontoto/object-mother-pattern/pull/52),
  [`9ddf1f4`](https://github.com/adriamontoto/object-mother-pattern/commit/9ddf1f48150c97dedc4af2c6b2da4d2863f88f07))

## v0.2.0 (2025-06-07)

### 🐛 Bug Fixes

- Remove build when creating a new version
  ([`8e3a17b`](https://github.com/adriamontoto/object-mother-pattern/commit/8e3a17bdeaf3b8c4c9fccae92fafeaa338fc8a7d))

- Remove nextafter function and inf
  ([`24a4f52`](https://github.com/adriamontoto/object-mother-pattern/commit/24a4f52103296a6a0132d7a9b340a139100deaf7))

### ✨ Features

- Implement adjustable probability of true boolean creation
  ([#49](https://github.com/adriamontoto/object-mother-pattern/pull/49),
  [`04e54a0`](https://github.com/adriamontoto/object-mother-pattern/commit/04e54a0091a0eb930709a2d190614c74ee6f3d96))

## v0.1.1 (2025-05-25)

### 🐛 Bug Fixes

- Update password tests to create correct passwords
  ([`b2548b7`](https://github.com/adriamontoto/object-mother-pattern/commit/b2548b72000bfbba674eab06e0c12b7f112e098e))

## v0.1.0 (2025-05-25)

### 🐛 Bug Fixes

- Add coverage pragma comments for edge case handling in NameMother and TextMother
  ([`2fa0d81`](https://github.com/adriamontoto/object-mother-pattern/commit/2fa0d8115ea6a7ca0fe2942db3fb774365e766a9))

- Add coverage pragma comments for list, set, tuple, dict, and datetime types in BaseMother class
  ([`1a981df`](https://github.com/adriamontoto/object-mother-pattern/commit/1a981df1746c5b71bd5f62f88254a2b0b81e629a))

- Add coverage pragma comments in DatetimeMother and NameMother for clarity
  ([`13987bd`](https://github.com/adriamontoto/object-mother-pattern/commit/13987bda5528189424218501b17ae8c254083589))

- Fix lint and coverage returning errors
  ([`a7b14e6`](https://github.com/adriamontoto/object-mother-pattern/commit/a7b14e6bd100fe5c2f38f4fdb52e0cbfd16ee532))

- Fix number of decimals when generating a float value
  ([`17a4c7c`](https://github.com/adriamontoto/object-mother-pattern/commit/17a4c7cbc8e312102db0e8050003a8b3730acc7e))

- Implement timezone awareness to DatetimeMother
  ([`a5975d0`](https://github.com/adriamontoto/object-mother-pattern/commit/a5975d072b3789d8893849490e75d45dbfa3745f))

- Improve error messages and handle edge cases in FloatMother
  ([`b9655a5`](https://github.com/adriamontoto/object-mother-pattern/commit/b9655a5ad99b3bf29d5a166936d87abbae6b1050))

- Remove invalid type NoneType
  ([`75d6bb8`](https://github.com/adriamontoto/object-mother-pattern/commit/75d6bb81db6745c202fc9ece0d58d1ec2b8b169e))

- Streamline FloatMother to handle equal min and max values correctly
  ([`993c203`](https://github.com/adriamontoto/object-mother-pattern/commit/993c203b48a8872fbc6ecc38128d7a8d82943af7))

- Update bug template
  ([`48e6b58`](https://github.com/adriamontoto/object-mother-pattern/commit/48e6b587f0751eb4e96d543dce8d6effd9d8f457))

- Update float mother tests to allow zero values
  ([`447c34d`](https://github.com/adriamontoto/object-mother-pattern/commit/447c34dc4d4febdc9f17dd71b51bc86e50a7414f))

- Update import paths for StringMother in StringUuidMother and MacAddressMother
  ([`129e1d0`](https://github.com/adriamontoto/object-mother-pattern/commit/129e1d022d971bc5f672a237bbeeac23e3a51e84))

- Update python-dateutil dependency upper bound to <3.0.0
  ([`17084a2`](https://github.com/adriamontoto/object-mother-pattern/commit/17084a2dce8a7253097ae2b520ad3f48a9c3933c))

- Update StringDatetimeMother tests to use DatetimeMother for invalid type checks
  ([`4c6780b`](https://github.com/adriamontoto/object-mother-pattern/commit/4c6780b2530422ecc450c7ed69957d974b35b19e))

- **out of range**: Fix out of range method by adding an epsilon to the range
  ([`e3aa831`](https://github.com/adriamontoto/object-mother-pattern/commit/e3aa8312e7ecdbda73063ec815fdc97e68ec4f0e))

- **tests**: Ensure positive min_length in PasswordMother random_length tests
  ([`c7a5336`](https://github.com/adriamontoto/object-mother-pattern/commit/c7a5336c9207491a49ea55e2d90246332e5bab11))

### 📦 Build System

- Add new dependencies to the package
  ([`9a69232`](https://github.com/adriamontoto/object-mother-pattern/commit/9a692320a9f2bdc2f174a31e86ad7088a26e432f))

- Create version 2024.12.21
  ([`9d6c326`](https://github.com/adriamontoto/object-mother-pattern/commit/9d6c32630a0bae1ed4733a45c8358daf7ac761d4))

- Make package versions more permissible
  ([`d97a13f`](https://github.com/adriamontoto/object-mother-pattern/commit/d97a13f7105a4b61c41cb35e27baa304df32c328))

- Remove linting error when removing noqa comments
  ([`0bbb523`](https://github.com/adriamontoto/object-mother-pattern/commit/0bbb523cd00461ac9009db572d01fc0c7f3cbcd3))

- Remove pytest-asyncio from development requirements
  ([`510c093`](https://github.com/adriamontoto/object-mother-pattern/commit/510c09357739c6148b27b11fbdb70ab78e9d600a))

- Simplify .gitignore file
  ([`bf8800f`](https://github.com/adriamontoto/object-mother-pattern/commit/bf8800fbc95bca0e5b082a45328b87591b74d800))

- Simplify .gitignore file
  ([`7205927`](https://github.com/adriamontoto/object-mother-pattern/commit/72059274ae32d4eb2b02ab36d7085390580772f6))

- Update .gitignore to exclude all coverage files
  ([`b0af1a1`](https://github.com/adriamontoto/object-mother-pattern/commit/b0af1a16cea1954c5959fc5ad65dbb55af72f829))

- Update .gitignore to exclude coverage and environment folders
  ([`ed21e12`](https://github.com/adriamontoto/object-mother-pattern/commit/ed21e1204e33c5637cf43457c3fb08f48c30f7ff))

- Update faker requirement
  ([`0ca9ee3`](https://github.com/adriamontoto/object-mother-pattern/commit/0ca9ee3277d872bcdfdb1d2dc569867d4afb6182))

### ✨ Features

- Add BoolMother class for generating random boolean values
  ([`e5fae0e`](https://github.com/adriamontoto/object-mother-pattern/commit/e5fae0eae347953e9e30853728ba3a5deb1f2c06))

- Add echos to print the status of the command in makefile
  ([`05c2363`](https://github.com/adriamontoto/object-mother-pattern/commit/05c23638f2f82bb0a65d358cd97f586c96de793b))

- Add IntegerMother class for generating random integers
  ([`dabe2fc`](https://github.com/adriamontoto/object-mother-pattern/commit/dabe2fc8272dfc5cfccbf0a22e5d31ddb8b01fbe))

- Add invalid_value method to StringDateMother and StringDatetimeMother classes
  ([`b11b645`](https://github.com/adriamontoto/object-mother-pattern/commit/b11b645d4133903bb4abee541077cc4b017ddc8c))

- Add TLD domains list
  ([`b0713b2`](https://github.com/adriamontoto/object-mother-pattern/commit/b0713b209bc4e7b6f93c378480cfa4c4b3677197))

- Create alias for install dev dependencies and execute tests
  ([`ec2f9d1`](https://github.com/adriamontoto/object-mother-pattern/commit/ec2f9d1d1f476c6fa677da4e63f7f307f3410339))

- Enhance words list retrieval by filtering out comments and empty lines; update file modification
  timestamp
  ([`ea990cf`](https://github.com/adriamontoto/object-mother-pattern/commit/ea990cfb1812178297c2bfe9fabed7feb09d1fd0))

- First commit :D
  ([`11f12a5`](https://github.com/adriamontoto/object-mother-pattern/commit/11f12a59075587f3a3031859841b5b018a947e7a))

- Implement a script to update list of the packages
  ([`ae7b962`](https://github.com/adriamontoto/object-mother-pattern/commit/ae7b96286c0692ca579bec18376f1e158b650116))

- Implement AWS cloud regions retrieval and local update functionality
  ([`423f0af`](https://github.com/adriamontoto/object-mother-pattern/commit/423f0af13e7eaebb5ba899b1206e9cfbcc32d24a))

- Implement AwsCloudRegionMother for generating random AWS cloud region values
  ([`93fac91`](https://github.com/adriamontoto/object-mother-pattern/commit/93fac91fbd173923ec7f14cdc95b5628a43bc418))

- Implement base mother
  ([`e9a56da`](https://github.com/adriamontoto/object-mother-pattern/commit/e9a56da55b374504a01830fb1099ce1bf959d8bf))

- Implement BtcWalletMother for generating random BTC wallet addresses
  ([`107f43f`](https://github.com/adriamontoto/object-mother-pattern/commit/107f43f283004d10d5e4fb13f7ba8b0d257bff6a))

- Implement BytesMother
  ([`7a9504e`](https://github.com/adriamontoto/object-mother-pattern/commit/7a9504edadf36b6fe653217fcadbd699978a87f2))

- Implement Date and Datetime mothers with corresponding tests
  ([`a5e20c3`](https://github.com/adriamontoto/object-mother-pattern/commit/a5e20c3e161d19e2e8d90be9021726089c3046cb))

- Implement EnumerationMother for generating random enum values of the given enumeration
  ([`97d2f9d`](https://github.com/adriamontoto/object-mother-pattern/commit/97d2f9dc98bcf7027c26bc7bfa27f86b2baff3c6))

- Implement FloatMother class for generating random float values
  ([`9b2dafc`](https://github.com/adriamontoto/object-mother-pattern/commit/9b2dafc5aa45b5e37c90aa7f6eafc3af42c01e05))

- Implement FullNameMother and UsernameMother for generating random names and usernames
  ([`e82f4d4`](https://github.com/adriamontoto/object-mother-pattern/commit/e82f4d48c37fca4ddd8e8c9576f19c96620966c1))

- Implement Ipv4, Ipv6 network and address mothers for random value generation
  ([`32aec20`](https://github.com/adriamontoto/object-mother-pattern/commit/32aec20809fd438dde74368eeb710823680b55f0))

- Implement MacAddressMother for generating random MAC addresses
  ([`bd4e60f`](https://github.com/adriamontoto/object-mother-pattern/commit/bd4e60f2faac70d3a4f707520700506d67fa8f4f))

- Implement NameMother class for generating random name values
  ([`b44eb93`](https://github.com/adriamontoto/object-mother-pattern/commit/b44eb93eb3f7ccec5e3db35fdf5596c9751cdca4))

- Implement out_of_range method to FloatMother and IntegerMother
  ([`782f0f0`](https://github.com/adriamontoto/object-mother-pattern/commit/782f0f0f5de7ca5b8589afecbde66c6b5f0177d9))

- Implement positive_or_zero and negative_or_zero methods in IntegerMother
  ([`a5a7eb6`](https://github.com/adriamontoto/object-mother-pattern/commit/a5a7eb64c0b26e83418c31111740e604e539deac))

- Implement StringMother class for generating random string values
  ([`aaf92fa`](https://github.com/adriamontoto/object-mother-pattern/commit/aaf92fa8d89a28f6c6f7557e8ad88ded9f6833fe))

- Implement StringUUIDMother and UUIDMother classes with corresponding tests
  ([`bc02a5c`](https://github.com/adriamontoto/object-mother-pattern/commit/bc02a5cfde314087c87a73f6527d3d1bcd75a2fa))

- Implement TextMother class for generating random text values
  ([`212f61d`](https://github.com/adriamontoto/object-mother-pattern/commit/212f61dbc39c171cb5a606772204daa91c9ef72a))

- Implement true and false methods to BooleanMother
  ([`b9b5990`](https://github.com/adriamontoto/object-mother-pattern/commit/b9b59903ef6c56b4e7f5cf767c491f0c4059cca1))

- Random choose the case for btc wallets
  ([`9c8eb4b`](https://github.com/adriamontoto/object-mother-pattern/commit/9c8eb4be8f6d45374070fc0d271102fb07b0fe0b))

- Remove stdout outputs when not using VERBOSE=true
  ([`0301cf4`](https://github.com/adriamontoto/object-mother-pattern/commit/0301cf4cf620db391c36cdb16a2febabac665a3a))

- Simplify float mother api
  ([`a6b0d15`](https://github.com/adriamontoto/object-mother-pattern/commit/a6b0d15ccfdfb33a571a497f6ebf3ffa39d1203a))

- Simplify string mother api
  ([`69229ba`](https://github.com/adriamontoto/object-mother-pattern/commit/69229ba2015cd2c60f102a10527b95bfc5ffdd76))

- Update FloatMother to allow random decimal places when not specified
  ([`c0aff1b`](https://github.com/adriamontoto/object-mother-pattern/commit/c0aff1bcf20d33456622ac7273a6ac2bd1a41075))

- **aws regions**: Add invalid_value method to AwsCloudRegionMother and tests
  ([`8d49b96`](https://github.com/adriamontoto/object-mother-pattern/commit/8d49b969441a9ac8daccdf3dbf95d1550494f642))

- **identifiers**: Add Spanish DNI Mother implementation
  ([`23a8d58`](https://github.com/adriamontoto/object-mother-pattern/commit/23a8d58895c9db4f0140fef5d58ed9b56493e539))

- **identifiers**: Implement nie mother
  ([`511c954`](https://github.com/adriamontoto/object-mother-pattern/commit/511c954ebb301d13c6060586711a433fd0bd3b00))

- **people**: Implement password mother
  ([`ea9c711`](https://github.com/adriamontoto/object-mother-pattern/commit/ea9c711291ecf6c8d41c4fa16b7371af6a8144ae))

### 🚀 Performance Improvements

- Improve boolean mother performance
  ([`d4c23e3`](https://github.com/adriamontoto/object-mother-pattern/commit/d4c23e3be2ab167bb3b36e31a860008249bdd26c))

- Improve bytes mother performance
  ([`599e21b`](https://github.com/adriamontoto/object-mother-pattern/commit/599e21bcdc2881abc10fa410a2105919a76a7698))

- Improve float mother performance
  ([`eeed82e`](https://github.com/adriamontoto/object-mother-pattern/commit/eeed82ed663d4ff2283f6f6d8d57c9c9091f8ba0))

- Improve integer mother performance
  ([`bcf94fc`](https://github.com/adriamontoto/object-mother-pattern/commit/bcf94fca14c6aa596ca8f7c0dec6ec25ee850739))

- Improve string mother performance and implement new methods
  ([`a4b1c45`](https://github.com/adriamontoto/object-mother-pattern/commit/a4b1c453d40800c506fc032598a0859ca21e2652))

- Improve uuid mothers performance
  ([`0ea25b7`](https://github.com/adriamontoto/object-mother-pattern/commit/0ea25b70b5ffd3e6cd4eb952dd3fac8ca0e5ed2f))
