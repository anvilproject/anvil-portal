# Changelog

## [2.45.0](https://github.com/anvilproject/anvil-portal/compare/v2.44.2...v2.45.0) (2026-12-18)


### Features

* show the outline on news posts by default ([#4417](https://github.com/anvilproject/anvil-portal/issues/4417)) ([#4418](https://github.com/anvilproject/anvil-portal/issues/4418)) ([75b2bbc](https://github.com/anvilproject/anvil-portal/commit/75b2bbc229f4bb7b301ce52be7d3bf8feb3e3f7e))


### Content

* add the "Navigating Your AnVIL OMOP Datasets" news post ([#4421](https://github.com/anvilproject/anvil-portal/issues/4421)) ([f5e3e13](https://github.com/anvilproject/anvil-portal/commit/f5e3e132e5e963424b4c0769a4adba67a41ee6cd))
* add the image for the "Navigating Your AnVIL OMOP Datasets" news post ([#4420](https://github.com/anvilproject/anvil-portal/issues/4420)) ([e01aa0a](https://github.com/anvilproject/anvil-portal/commit/e01aa0a93b8d10e9874d4c3af56e27ff9138d2a8))
* fix the dbGaP link for the eMERGE imputed array data in the navigating OMOP datasets post ([#4423](https://github.com/anvilproject/anvil-portal/issues/4423)) ([18cb770](https://github.com/anvilproject/anvil-portal/commit/18cb770d25a55fcf57286b161fc215056846780c))
* fix the dbGaP link for the eMERGE imputed array data in the OMOP launch post ([#4422](https://github.com/anvilproject/anvil-portal/issues/4422)) ([23ab634](https://github.com/anvilproject/anvil-portal/commit/23ab634b30ad8435e3b2d3689ebaf73336367990))
* link the "Navigating Your AnVIL OMOP Datasets" post from the clinical resource page ([#4424](https://github.com/anvilproject/anvil-portal/issues/4424)) ([3d0d6b5](https://github.com/anvilproject/anvil-portal/commit/3d0d6b505b3b8a55cdd19ee9889facbc5a29a14a))

## [2.44.2](https://github.com/anvilproject/anvil-portal/compare/v2.44.1...v2.44.2) (2026-12-15)


### Chores

* **deps-dev:** bump cross-spawn from 7.0.6 to 7.1.2 ([#4372](https://github.com/anvilproject/anvil-portal/issues/4372)) ([15a8ed7](https://github.com/anvilproject/anvil-portal/commit/15a8ed7d71e1ea6675ddffb22ef80c09b866ac17))
* **deps:** bump dompurify from 3.4.17 to 3.5.1 ([#4383](https://github.com/anvilproject/anvil-portal/issues/4383)) ([bab2db3](https://github.com/anvilproject/anvil-portal/commit/bab2db35d3fd20209c90a65b3ca0cd9fd69671a1))
* drop husky's deprecated hook lines and make the gitleaks check exit on its own ([#4378](https://github.com/anvilproject/anvil-portal/issues/4378)) ([#4379](https://github.com/anvilproject/anvil-portal/issues/4379)) ([4e25003](https://github.com/anvilproject/anvil-portal/commit/4e25003e955c06021b3c04e1601627095477aa37))
* move analytics and disease-codes from pip to uv ([#4382](https://github.com/anvilproject/anvil-portal/issues/4382)) ([#4386](https://github.com/anvilproject/anvil-portal/issues/4386)) ([365e58b](https://github.com/anvilproject/anvil-portal/commit/365e58b57fd85e9cf6f8ab17fa4c4fa5395b755d))
* move the analytics report to `analytics-6.1.0` and November 2026 ([#4377](https://github.com/anvilproject/anvil-portal/issues/4377)) ([#4388](https://github.com/anvilproject/anvil-portal/issues/4388)) ([9aec47e](https://github.com/anvilproject/anvil-portal/commit/9aec47eb7b89d36d8b42111e9448dc48b36be32e))
* move the analytics report to `analytics-6.2.0` and regenerate November 2026 ([#4408](https://github.com/anvilproject/anvil-portal/issues/4408)) ([d7c97a2](https://github.com/anvilproject/anvil-portal/commit/d7c97a2d74a7221afed4302581e4d62fa87f6dd0))
* move to Node 26 ([#4406](https://github.com/anvilproject/anvil-portal/issues/4406)) ([#4412](https://github.com/anvilproject/anvil-portal/issues/4412)) ([cfea7d0](https://github.com/anvilproject/anvil-portal/commit/cfea7d076093f2013cce07edaf73765ec6fe2cd0))
* remove the unused `isomorphic-dompurify` dependency ([#4384](https://github.com/anvilproject/anvil-portal/issues/4384)) ([#4387](https://github.com/anvilproject/anvil-portal/issues/4387)) ([acbf97a](https://github.com/anvilproject/anvil-portal/commit/acbf97a6030bac97d570a7446699c14f163c285b))
* replace `esrun` with `tsx` in npm scripts ([#4349](https://github.com/anvilproject/anvil-portal/issues/4349)) ([#4381](https://github.com/anvilproject/anvil-portal/issues/4381)) ([09bc47b](https://github.com/anvilproject/anvil-portal/commit/09bc47b688c8079ca6ae4ff0b3ed43372986d4d8))
* run gitleaks first in the pre-commit hook and fail when it is missing ([#4374](https://github.com/anvilproject/anvil-portal/issues/4374)) ([54df724](https://github.com/anvilproject/anvil-portal/commit/54df724b488e333e90fff567542794d742a64b2b))
* update `glob` to 14 for GHSA-qxr8-q827-836c and GHSA-c6wh-w8c3-cv3g ([#4373](https://github.com/anvilproject/anvil-portal/issues/4373)) ([#4389](https://github.com/anvilproject/anvil-portal/issues/4389)) ([8de633d](https://github.com/anvilproject/anvil-portal/commit/8de633d35d01e1d2adece278721c1c50a3e3d280))
* update `minimatch` to 11 for GHSA-g3hv-75wg-m249 ([#4345](https://github.com/anvilproject/anvil-portal/issues/4345)) ([#4371](https://github.com/anvilproject/anvil-portal/issues/4371)) ([4f19ec6](https://github.com/anvilproject/anvil-portal/commit/4f19ec6f953b8eeea5439d8040c4b2cfd951cd3d))
* upgrade `@databiosphere/findable-ui` to 65 and MUI to 9 ([#4410](https://github.com/anvilproject/anvil-portal/issues/4410)) ([#4411](https://github.com/anvilproject/anvil-portal/issues/4411)) ([adc03ce](https://github.com/anvilproject/anvil-portal/commit/adc03ce2d520d0d3d6d85798f05f924ca7a99575))
* upgrade `@databiosphere/findable-ui` to v64 ([#4376](https://github.com/anvilproject/anvil-portal/issues/4376)) ([#4385](https://github.com/anvilproject/anvil-portal/issues/4385)) ([4247b51](https://github.com/anvilproject/anvil-portal/commit/4247b51463e3b39f37f548dacb8e78cf0fb9963e))
* verify and rename the misnamed `EXCLUDE_PAGES_FILTER` audience filter ([#4102](https://github.com/anvilproject/anvil-portal/issues/4102)) ([#4217](https://github.com/anvilproject/anvil-portal/issues/4217)) ([ca73fa3](https://github.com/anvilproject/anvil-portal/commit/ca73fa36caec194eb834d69b21177ef07a086232))


### Content

* add a Using Clinical Data section linking the OMOP launch post to the Clinical Resource page ([97c5a4b](https://github.com/anvilproject/anvil-portal/commit/97c5a4bd0cd6297a3f99f240123befdb80ad09cb))
* add a Workflows section with the PRS video demo to the Clinical Resource page ([789df64](https://github.com/anvilproject/anvil-portal/commit/789df64f54d205296526f29df6c2111c35b0dc50))
* add December 2026 AnVIL newsletter ([#4391](https://github.com/anvilproject/anvil-portal/issues/4391)) ([#4392](https://github.com/anvilproject/anvil-portal/issues/4392)) ([89d2dd4](https://github.com/anvilproject/anvil-portal/commit/89d2dd498d3cb674b30a11058d029b762c25753c))
* add guidance on importing large OMOP tables to the OMOP launch post ([07dc6de](https://github.com/anvilproject/anvil-portal/commit/07dc6de36832b3ce20a1202c141efe7ebc3390f4))
* add news post announcing Rainstone for Galaxy on AnVIL ([#4404](https://github.com/anvilproject/anvil-portal/issues/4404)) ([#4405](https://github.com/anvilproject/anvil-portal/issues/4405)) ([3d6afbe](https://github.com/anvilproject/anvil-portal/commit/3d6afbe1c34ee9ed7e93780cacedc825eaa30d26))
* add Rainstone cost reporting and the DREAM Challenge banner to the December 2026 newsletter ([#4391](https://github.com/anvilproject/anvil-portal/issues/4391)) ([#4415](https://github.com/anvilproject/anvil-portal/issues/4415)) ([cca64ae](https://github.com/anvilproject/anvil-portal/commit/cca64ae07ab1832ffd507e1fa053de6adcb10cd6))
* link the PRS video demo directly instead of its playlist on the Clinical Resource page ([e87dda2](https://github.com/anvilproject/anvil-portal/commit/e87dda21d18c1b7d1f5f033b471917dfee2ba654))
* update the December 2026 AnVIL newsletter ([#4391](https://github.com/anvilproject/anvil-portal/issues/4391)) ([#4413](https://github.com/anvilproject/anvil-portal/issues/4413)) ([172eabe](https://github.com/anvilproject/anvil-portal/commit/172eabe8a20b22f32e38c57a8d5aced8ceee977e))

## [2.44.1](https://github.com/anvilproject/anvil-portal/compare/v2.44.0...v2.44.1) (2026-12-01)


### Content

* add blog post and data library links to the November 2026 release notes ([#4369](https://github.com/anvilproject/anvil-portal/issues/4369)) ([#4370](https://github.com/anvilproject/anvil-portal/issues/4370)) ([a918555](https://github.com/anvilproject/anvil-portal/commit/a9185553eafbea22306abe83eb500ae82ca0de21))
* unhide the November 2026 data release blog posts and the Jill Moore Q&A ([#4350](https://github.com/anvilproject/anvil-portal/issues/4350)) ([#4352](https://github.com/anvilproject/anvil-portal/issues/4352)) ([05f0761](https://github.com/anvilproject/anvil-portal/commit/05f0761470d30658ebcf5ad7205a39ff1e38d4aa))


### Tests

* cover the tornado, oauthlib, urllib3, certifi, csv-parse and sonarjs updates ([#4346](https://github.com/anvilproject/anvil-portal/issues/4346)) ([#4347](https://github.com/anvilproject/anvil-portal/issues/4347)) ([ee54f16](https://github.com/anvilproject/anvil-portal/commit/ee54f1678c9c8b570e2d78ed95756cd1089c4e1e))


### Continuous Integration

* remove the default assignee from the Dependabot config ([#4351](https://github.com/anvilproject/anvil-portal/issues/4351)) ([7fe483b](https://github.com/anvilproject/anvil-portal/commit/7fe483bdbb2847aa936d6b5772cf7cfc03edf853))
* remove the default assignee from the Dependabot config ([#4353](https://github.com/anvilproject/anvil-portal/issues/4353)) ([7fe483b](https://github.com/anvilproject/anvil-portal/commit/7fe483bdbb2847aa936d6b5772cf7cfc03edf853))

## [2.44.0](https://github.com/anvilproject/anvil-portal/compare/v2.43.1...v2.44.0) (2026-11-30)


### Features

* add the AnVIL mailing list sign-up to the home page, footer, News and Events pages ([#4253](https://github.com/anvilproject/anvil-portal/issues/4253)) ([#4254](https://github.com/anvilproject/anvil-portal/issues/4254)) ([224c369](https://github.com/anvilproject/anvil-portal/commit/224c36938e6a9f463fc3b6ddc36712d1669c1f61))
* let `fetch-citations` keep hand-added publications that don't cite the AnVIL paper ([#4237](https://github.com/anvilproject/anvil-portal/issues/4237)) ([#4239](https://github.com/anvilproject/anvil-portal/issues/4239)) ([a0ca3a8](https://github.com/anvilproject/anvil-portal/commit/a0ca3a85e40ee5928e8dbcf6894875ba6c4bd053))
* let fetch-citations keep hand-added publications that don't cite the anvil paper ([#4237](https://github.com/anvilproject/anvil-portal/issues/4237)) ([a0ca3a8](https://github.com/anvilproject/anvil-portal/commit/a0ca3a85e40ee5928e8dbcf6894875ba6c4bd053))


### Bug Fixes

* make `fetch-citations` fail loudly when a Semantic Scholar or Crossref request fails ([#4234](https://github.com/anvilproject/anvil-portal/issues/4234)) ([#4240](https://github.com/anvilproject/anvil-portal/issues/4240)) ([041a7cf](https://github.com/anvilproject/anvil-portal/commit/041a7cfed64ca7f077a0f088eb96ab2f4c400e76))
* spot preprints by Crossref `subtype` and label bioRxiv and medRxiv in `fetch-citations` ([#4235](https://github.com/anvilproject/anvil-portal/issues/4235)) ([#4246](https://github.com/anvilproject/anvil-portal/issues/4246)) ([476908b](https://github.com/anvilproject/anvil-portal/commit/476908b73c5249d5ff4257ceca4e77824b5e5d55))


### Chores

* **deps-dev:** bump csv-parse from 5.6.0 to 7.0.3 ([#4303](https://github.com/anvilproject/anvil-portal/issues/4303)) ([3f493b7](https://github.com/anvilproject/anvil-portal/commit/3f493b7810ed53d763d63689544a42edb7a61831))
* **deps-dev:** bump eslint-plugin-sonarjs from 3.0.7 to 4.2.2 ([#4331](https://github.com/anvilproject/anvil-portal/issues/4331)) ([9838b42](https://github.com/anvilproject/anvil-portal/commit/9838b427cd8023d33acd60b4a17a33adea75aba5))
* **deps:** bump certifi from 2026.7.22 to 2026.11.20 in /analytics ([#4314](https://github.com/anvilproject/anvil-portal/issues/4314)) ([3064905](https://github.com/anvilproject/anvil-portal/commit/306490569d01618bbe0f951157f69bd2b234f95d))
* **deps:** bump oauthlib from 3.3.1 to 4.0.1 in /analytics ([#4224](https://github.com/anvilproject/anvil-portal/issues/4224)) ([370cc1f](https://github.com/anvilproject/anvil-portal/commit/370cc1fe0c6a6ad29a3a391e9f0270278d633885))
* **deps:** bump pyasn1 from 0.6.4 to 0.6.5 in /analytics ([#4222](https://github.com/anvilproject/anvil-portal/issues/4222)) ([ca418b2](https://github.com/anvilproject/anvil-portal/commit/ca418b254d396a4293e57b6e51157fe15b857e9c))
* **deps:** bump tornado from 6.5.7 to 6.6.1 in /scripts/disease-codes ([#4244](https://github.com/anvilproject/anvil-portal/issues/4244)) ([0c444b8](https://github.com/anvilproject/anvil-portal/commit/0c444b8bcf52df06c2f53e72a4f0e4499ca935bf))
* **deps:** bump urllib3 from 2.7.0 to 2.8.0 in /analytics ([#4163](https://github.com/anvilproject/anvil-portal/issues/4163)) ([17b7468](https://github.com/anvilproject/anvil-portal/commit/17b7468153cc7376f79d1357c25ca946a89aab5d))
* update findable-ui to 63.0.0 and move secondary buttons to the outlined presets ([#4247](https://github.com/anvilproject/anvil-portal/issues/4247)) ([#4248](https://github.com/anvilproject/anvil-portal/issues/4248)) ([1ffd6e5](https://github.com/anvilproject/anvil-portal/commit/1ffd6e55ad6144f03463d34fd2420797522897a0))


### Content

* add anvil release notes for november 2026 ([#4249](https://github.com/anvilproject/anvil-portal/issues/4249)) ([#4251](https://github.com/anvilproject/anvil-portal/issues/4251)) ([99c58bb](https://github.com/anvilproject/anvil-portal/commit/99c58bb37e78c8e24403c4bd283b3efe8dc332a1))
* add the november 2026 data release blog posts and the jill moore q&a ([#4250](https://github.com/anvilproject/anvil-portal/issues/4250)) ([#4252](https://github.com/anvilproject/anvil-portal/issues/4252)) ([31f8d5b](https://github.com/anvilproject/anvil-portal/commit/31f8d5b91fd0cb2cb4397853cd61fc0e19ab8656))
* refresh AnVIL citations data on /explore/citations ([#4229](https://github.com/anvilproject/anvil-portal/issues/4229)) ([#4232](https://github.com/anvilproject/anvil-portal/issues/4232)) ([f31a103](https://github.com/anvilproject/anvil-portal/commit/f31a103a048632ed3837904014c0d5d0635381ff))


### Performance Improvements

* bump the analytics pin to `analytics-5.1.3` for non-blocking Chart.js and fonts ([#4228](https://github.com/anvilproject/anvil-portal/issues/4228)) ([#4242](https://github.com/anvilproject/anvil-portal/issues/4242)) ([168d68a](https://github.com/anvilproject/anvil-portal/commit/168d68ab5215899272fa898e205417f927e49fba))


### Tests

* add a test runner so scripts like `fetch-citations` can be unit-tested in CI ([#4241](https://github.com/anvilproject/anvil-portal/issues/4241)) ([#4243](https://github.com/anvilproject/anvil-portal/issues/4243)) ([161d1d4](https://github.com/anvilproject/anvil-portal/commit/161d1d45739bbc3234727b3332efac1188ba498b))


### Continuous Integration

* monthly single Dependabot updates with a 7-day cooldown, plus GitHub Actions updates ([#4265](https://github.com/anvilproject/anvil-portal/issues/4265)) ([39b6e9a](https://github.com/anvilproject/anvil-portal/commit/39b6e9a0ff9519b3a0c3c5567f98bc9387828ac5))

## [2.43.1](https://github.com/anvilproject/anvil-portal/compare/v2.43.0...v2.43.1) (2026-11-12)


### Content

* add the January 2027 AnVIL 101 virtual workshop ([#4225](https://github.com/anvilproject/anvil-portal/issues/4225)) ([#4231](https://github.com/anvilproject/anvil-portal/issues/4231)) ([9bb6e76](https://github.com/anvilproject/anvil-portal/commit/9bb6e76f7cf9227ba75c7286a7655c083bb837bf))

## [2.43.0](https://github.com/anvilproject/anvil-portal/compare/v2.42.2...v2.43.0) (2026-11-09)


### Features

* add nih ras ial2 account linking recertification banner ([#4215](https://github.com/anvilproject/anvil-portal/issues/4215)) ([#4216](https://github.com/anvilproject/anvil-portal/issues/4216)) ([2e19887](https://github.com/anvilproject/anvil-portal/commit/2e198879c4e52b936cf55446eeed61433b5a0c90))


### Bug Fixes

* analytics page: update the stylesheet, match the logo size and render it in html ([#4201](https://github.com/anvilproject/anvil-portal/issues/4201)) ([#4213](https://github.com/anvilproject/anvil-portal/issues/4213)) ([3458d6c](https://github.com/anvilproject/anvil-portal/commit/3458d6ca855c2c02bf1402e7d477c65c3a6abb69))


### Chores

* update findable-ui to 58.0.0 and migrate to the in-flow header ([#4207](https://github.com/anvilproject/anvil-portal/issues/4207)) ([#4208](https://github.com/anvilproject/anvil-portal/issues/4208)) ([0706b19](https://github.com/anvilproject/anvil-portal/commit/0706b19b6ce0394359c658081f24baeef5fb0338))
* update findable-ui to 60.0.0 and remove react-dropzone ([#4220](https://github.com/anvilproject/anvil-portal/issues/4220)) ([#4221](https://github.com/anvilproject/anvil-portal/issues/4221)) ([41c12e4](https://github.com/anvilproject/anvil-portal/commit/41c12e42e590746de3e38691846c527d8a4c71eb))


### Content

* add a photo above the keynotes section of the acc 2026 conference report ([#4211](https://github.com/anvilproject/anvil-portal/issues/4211)) ([#4212](https://github.com/anvilproject/anvil-portal/issues/4212)) ([27b1e32](https://github.com/anvilproject/anvil-portal/commit/27b1e32f55c4d340fd84413e6ae8c1b7b2495c04))
* correct the ga4k v5 methylome sequencing count ([#4226](https://github.com/anvilproject/anvil-portal/issues/4226)) ([#4227](https://github.com/anvilproject/anvil-portal/issues/4227)) ([f7dbf36](https://github.com/anvilproject/anvil-portal/commit/f7dbf364e9e3a98802804d6e7288311f538fe56a))

## [2.42.2](https://github.com/anvilproject/anvil-portal/compare/v2.42.1...v2.42.2) (2026-10-27)


### Bug Fixes

* add descriptive titles to video embeds for accessibility ([#4200](https://github.com/anvilproject/anvil-portal/issues/4200)) ([#4205](https://github.com/anvilproject/anvil-portal/issues/4205)) ([0e7bebc](https://github.com/anvilproject/anvil-portal/commit/0e7bebc894c0b96ac7eeaa877a3e5d6c09a6a1dc))


### Content

* add ACC2026 conference report ([#4198](https://github.com/anvilproject/anvil-portal/issues/4198)) ([#4199](https://github.com/anvilproject/anvil-portal/issues/4199)) ([1c85a40](https://github.com/anvilproject/anvil-portal/commit/1c85a40a82e626f24381a6cd8f3f6656ac819104))
* add ACC2026 conference report [#4198](https://github.com/anvilproject/anvil-portal/issues/4198) ([1c85a40](https://github.com/anvilproject/anvil-portal/commit/1c85a40a82e626f24381a6cd8f3f6656ac819104))


### Code Refactoring

* replace findable button wrappers with mui button ([#4193](https://github.com/anvilproject/anvil-portal/issues/4193)) ([#4196](https://github.com/anvilproject/anvil-portal/issues/4196)) ([3d8926b](https://github.com/anvilproject/anvil-portal/commit/3d8926b30a8cb379212e8cbb1d69f405458f7155))

## [2.42.1](https://github.com/anvilproject/anvil-portal/compare/v2.42.0...v2.42.1) (2026-10-16)


### Chores

* update findable-ui and next.js to latest (16.4), and run npm audit fix ([#4187](https://github.com/anvilproject/anvil-portal/issues/4187)) ([#4189](https://github.com/anvilproject/anvil-portal/issues/4189)) ([3701d21](https://github.com/anvilproject/anvil-portal/commit/3701d216916807cf881259639e94d18a1e35237d))

## [2.42.0](https://github.com/anvilproject/anvil-portal/compare/v2.41.1...v2.42.0) (2026-10-12)


### Features

* let home page carousel cards expire on an end date ([#4178](https://github.com/anvilproject/anvil-portal/issues/4178)) ([#4180](https://github.com/anvilproject/anvil-portal/issues/4180)) ([025458f](https://github.com/anvilproject/anvil-portal/commit/025458f26c61e54a18019fbf121a4352a72bf9f1))


### Content

* add news announcement for galaxy on anvil gcp batch and galaxy 26.1 ([#4183](https://github.com/anvilproject/anvil-portal/issues/4183)) ([#4184](https://github.com/anvilproject/anvil-portal/issues/4184)) ([951746d](https://github.com/anvilproject/anvil-portal/commit/951746dba0b60232dae6cd79bb56884786de953d))

## [2.41.1](https://github.com/anvilproject/anvil-portal/compare/v2.41.0...v2.41.1) (2026-10-07)


### Content

* add cm4ai-anvil dream challenge event ([#4173](https://github.com/anvilproject/anvil-portal/issues/4173)) ([#4179](https://github.com/anvilproject/anvil-portal/issues/4179)) ([f9d32ab](https://github.com/anvilproject/anvil-portal/commit/f9d32abaa442dc19f297f460408fea6705177895))

## [2.41.0](https://github.com/anvilproject/anvil-portal/compare/v2.40.0...v2.41.0) (2026-10-06)


### Features

* show recent publications from the citations list on the home page ([#4166](https://github.com/anvilproject/anvil-portal/issues/4166)) ([#4172](https://github.com/anvilproject/anvil-portal/issues/4172)) ([eecc59d](https://github.com/anvilproject/anvil-portal/commit/eecc59dd846b5bb4e8ba9ad01387f1a300b48d0f))


### Content

* refresh anvil citations data on /explore/citations ([#4167](https://github.com/anvilproject/anvil-portal/issues/4167)) ([#4170](https://github.com/anvilproject/anvil-portal/issues/4170)) ([0c66c82](https://github.com/anvilproject/anvil-portal/commit/0c66c82e4712d95e693792137bb25f44a470f283))

## [2.40.0](https://github.com/anvilproject/anvil-portal/compare/v2.39.0...v2.40.0) (2026-09-29)


### Features

* add "other tools" section to the anvil clinical resource page ([#4157](https://github.com/anvilproject/anvil-portal/issues/4157)) ([#4158](https://github.com/anvilproject/anvil-portal/issues/4158)) ([1c5c5ef](https://github.com/anvilproject/anvil-portal/commit/1c5c5ef446027bea8c3e63dfa84b7f259c83ee92))

## [2.39.0](https://github.com/anvilproject/anvil-portal/compare/v2.38.6...v2.39.0) (2026-09-17)


### Features

* add imputation service reference panel preprint to the home page carousel ([#4153](https://github.com/anvilproject/anvil-portal/issues/4153)) ([#4154](https://github.com/anvilproject/anvil-portal/issues/4154)) ([7e1c58b](https://github.com/anvilproject/anvil-portal/commit/7e1c58b76172db8db719287243618a119a126174))


### Bug Fixes

* remove anvil community conference 2026 from the home page carousel and featured events ([#4144](https://github.com/anvilproject/anvil-portal/issues/4144)) ([#4155](https://github.com/anvilproject/anvil-portal/issues/4155)) ([a0fb1df](https://github.com/anvilproject/anvil-portal/commit/a0fb1dfa0002a0921ebcc3df75b8137d581ac750))


### Content

* add news item — anvil launches omop support ([#4150](https://github.com/anvilproject/anvil-portal/issues/4150)) ([#4151](https://github.com/anvilproject/anvil-portal/issues/4151)) ([82f65ed](https://github.com/anvilproject/anvil-portal/commit/82f65eda9f6ec165eab3237ffc91c8b00a84c3f5))

## [2.38.6](https://github.com/anvilproject/anvil-portal/compare/v2.38.5...v2.38.6) (2026-09-01)


### Bug Fixes

* events use start date instead of end date to determine upcoming vs past ([#4135](https://github.com/anvilproject/anvil-portal/issues/4135)) ([#4136](https://github.com/anvilproject/anvil-portal/issues/4136)) ([1b488af](https://github.com/anvilproject/anvil-portal/commit/1b488afec154760c8a6b045167f3c137d612d82f))

## [2.38.5](https://github.com/anvilproject/anvil-portal/compare/v2.38.4...v2.38.5) (2026-08-28)


### Chores

* remove obsolete data ingestion chart from data consortia page ([#4126](https://github.com/anvilproject/anvil-portal/issues/4126)) ([5de2004](https://github.com/anvilproject/anvil-portal/commit/5de2004bb01a43c5f48fe687451a7240813f716c))


### Content

* refresh AnVIL citations data on /explore/citations ([#4132](https://github.com/anvilproject/anvil-portal/issues/4132)) ([a37e385](https://github.com/anvilproject/anvil-portal/commit/a37e38548e5d5bb3b4e1974a6c77e23849519269))
* refresh home page dataset metrics from signed-in AnVIL Explorer data ([#4133](https://github.com/anvilproject/anvil-portal/issues/4133)) ([fa25321](https://github.com/anvilproject/anvil-portal/commit/fa25321099b603a750b8f470ce89c7a1ea0bdecc)), closes [#4122](https://github.com/anvilproject/anvil-portal/issues/4122)

## [2.38.4](https://github.com/anvilproject/anvil-portal/compare/v2.38.3...v2.38.4) (2026-08-27)


### Content

* add anvil release notes for september 2026 ([#4120](https://github.com/anvilproject/anvil-portal/issues/4120)) ([#4128](https://github.com/anvilproject/anvil-portal/issues/4128)) ([a626bd4](https://github.com/anvilproject/anvil-portal/commit/a626bd46368f3d77751615aa881b6f035e210cd4))

## [2.38.3](https://github.com/anvilproject/anvil-portal/compare/v2.38.2...v2.38.3) (2026-08-26)


### Chores

* don't use editable install for analytics package ([#4100](https://github.com/anvilproject/anvil-portal/issues/4100)) ([#4107](https://github.com/anvilproject/anvil-portal/issues/4107)) ([1ad5f0e](https://github.com/anvilproject/anvil-portal/commit/1ad5f0e909342c14ec9f0193365ce70d393f8c93))
* remove jsdelivr dependency from analytics dashboard ([#4099](https://github.com/anvilproject/anvil-portal/issues/4099)) ([#4113](https://github.com/anvilproject/anvil-portal/issues/4113)) ([a70abb7](https://github.com/anvilproject/anvil-portal/commit/a70abb7a656a68a9294dd11aa4efc774318e69ca))
* remove nih ras banner from anvilproject.org ([#4110](https://github.com/anvilproject/anvil-portal/issues/4110)) ([#4114](https://github.com/anvilproject/anvil-portal/issues/4114)) ([ab59eb7](https://github.com/anvilproject/anvil-portal/commit/ab59eb7a100ef304849b8e3194c1748a91a49ed7))
* scope stale 'change these values' banner in analytics constants ([#4103](https://github.com/anvilproject/anvil-portal/issues/4103)) ([#4117](https://github.com/anvilproject/anvil-portal/issues/4117)) ([f379a29](https://github.com/anvilproject/anvil-portal/commit/f379a29304367e7548819b708656b67432316d9c))


### Content

* replace pre-ras framework services step in galaxy getting-started guide ([#4106](https://github.com/anvilproject/anvil-portal/issues/4106)) ([#4115](https://github.com/anvilproject/anvil-portal/issues/4115)) ([764a94a](https://github.com/anvilproject/anvil-portal/commit/764a94af02263121a2459cb7190e95f638769061))
* update ACC 2026 event page from planning doc ([#4119](https://github.com/anvilproject/anvil-portal/issues/4119)) ([0b9ba19](https://github.com/anvilproject/anvil-portal/commit/0b9ba191da8d8a53d48d6c73165cb34846506b65))
* update gmail-recommending get-started pages to match institutional-email guidance ([#4105](https://github.com/anvilproject/anvil-portal/issues/4105)) ([#4116](https://github.com/anvilproject/anvil-portal/issues/4116)) ([1d9880f](https://github.com/anvilproject/anvil-portal/commit/1d9880ff2d9285af8c9ec465756781429554b44c))

## [2.38.2](https://github.com/anvilproject/anvil-portal/compare/v2.38.1...v2.38.2) (2026-08-19)


### Chores

* remove legacy analytics report generators ([#4079](https://github.com/anvilproject/anvil-portal/issues/4079)) ([#4096](https://github.com/anvilproject/anvil-portal/issues/4096)) ([8b3ec6e](https://github.com/anvilproject/anvil-portal/commit/8b3ec6e037d04c0d7034b6121c2a1d5801209c69))


### Content

* add biodata ascent event ([#4094](https://github.com/anvilproject/anvil-portal/issues/4094)) ([#4098](https://github.com/anvilproject/anvil-portal/issues/4098)) ([c0a89b0](https://github.com/anvilproject/anvil-portal/commit/c0a89b06e198eae5d2219419f5d410f55ee2288d))
* update overview of account setup page from account setup planning doc ([#4095](https://github.com/anvilproject/anvil-portal/issues/4095)) ([#4097](https://github.com/anvilproject/anvil-portal/issues/4097)) ([6b5deea](https://github.com/anvilproject/anvil-portal/commit/6b5deea937fe34f2b304c8ff425a73e3d10d1bc7))

## [2.38.1](https://github.com/anvilproject/anvil-portal/compare/v2.38.0...v2.38.1) (2026-08-11)


### Content

* update anvil acc 2026 notice with updates from planning doc ([#4090](https://github.com/anvilproject/anvil-portal/issues/4090)) ([#4092](https://github.com/anvilproject/anvil-portal/issues/4092)) ([08085b6](https://github.com/anvilproject/anvil-portal/commit/08085b66cb1cbb0053f6108bfe355310b330d5d7))

## [2.38.0](https://github.com/anvilproject/anvil-portal/compare/v2.37.1...v2.38.0) (2026-08-11)


### Features

* add a flag to toggle homepage carousel auto-rotation, and pause it ([#4086](https://github.com/anvilproject/anvil-portal/issues/4086)) ([#4087](https://github.com/anvilproject/anvil-portal/issues/4087)) ([31b10c0](https://github.com/anvilproject/anvil-portal/commit/31b10c0e9d213b5b39a96eb343759cf9c56b2548))

## [2.37.1](https://github.com/anvilproject/anvil-portal/compare/v2.37.0...v2.37.1) (2026-08-11)


### Chores

* exclude 2025-02-10 bot traffic from portal analytics report ([#4077](https://github.com/anvilproject/anvil-portal/issues/4077)) ([#4080](https://github.com/anvilproject/anvil-portal/issues/4080)) ([5bfeeed](https://github.com/anvilproject/anvil-portal/commit/5bfeeed29f24ebcb7572e52ecf0d63510ff7f365))
* exclude 2025-02-10 bot traffic from portal analytics report [#4077](https://github.com/anvilproject/anvil-portal/issues/4077) ([5bfeeed](https://github.com/anvilproject/anvil-portal/commit/5bfeeed29f24ebcb7572e52ecf0d63510ff7f365))
* update analytics to July 2026 ([#4074](https://github.com/anvilproject/anvil-portal/issues/4074)) ([#4075](https://github.com/anvilproject/anvil-portal/issues/4075)) ([d6c77b6](https://github.com/anvilproject/anvil-portal/commit/d6c77b69c74f4f72072fae35d26aff867f4619ef))
* update analytics to July 2026 [#4074](https://github.com/anvilproject/anvil-portal/issues/4074) ([d6c77b6](https://github.com/anvilproject/anvil-portal/commit/d6c77b69c74f4f72072fae35d26aff867f4619ef))


### Content

* feature acc2026 in the homepage carousel and hold it there ([#4082](https://github.com/anvilproject/anvil-portal/issues/4082)) ([#4083](https://github.com/anvilproject/anvil-portal/issues/4083)) ([0e6965b](https://github.com/anvilproject/anvil-portal/commit/0e6965b141bea889638edcf933e3175adfc0d0cb))

## [2.37.0](https://github.com/anvilproject/anvil-portal/compare/v2.36.0...v2.37.0) (2026-07-30)


### Features

* update pre-release notes to the card-based release-notes format ([#4062](https://github.com/anvilproject/anvil-portal/issues/4062)) ([#4063](https://github.com/anvilproject/anvil-portal/issues/4063)) ([3f9932c](https://github.com/anvilproject/anvil-portal/commit/3f9932c8536b917ddb0f5b6e3ae457187d8a3a3e))


### Content

* add anvil release notes for july 2026 ([#4061](https://github.com/anvilproject/anvil-portal/issues/4061)) ([#4065](https://github.com/anvilproject/anvil-portal/issues/4065)) ([f96f4a4](https://github.com/anvilproject/anvil-portal/commit/f96f4a4d7a0525cba33af30fbf576c83eaa8e820))
* amend july 2026 release notes to complete gregor data use limitation text ([#4066](https://github.com/anvilproject/anvil-portal/issues/4066)) ([#4067](https://github.com/anvilproject/anvil-portal/issues/4067)) ([230dbd0](https://github.com/anvilproject/anvil-portal/commit/230dbd079bf734080afeb0fe575f9eacc4079b8a))

## [2.36.0](https://github.com/anvilproject/anvil-portal/compare/v2.35.4...v2.36.0) (2026-07-23)


### Features

* add "anvil clinical resource" card and page to the learn section ([#3983](https://github.com/anvilproject/anvil-portal/issues/3983)) ([#4057](https://github.com/anvilproject/anvil-portal/issues/4057)) ([54c9a97](https://github.com/anvilproject/anvil-portal/commit/54c9a97e8ed26c8a79ca6829ed61b6ae5a92ab19))


### Content

* add anvil101 virtual workshop - october 2026 ([#4054](https://github.com/anvilproject/anvil-portal/issues/4054)) ([#4056](https://github.com/anvilproject/anvil-portal/issues/4056)) ([b2c8599](https://github.com/anvilproject/anvil-portal/commit/b2c8599efdc03ab4e3efe64f70a4ec556f289c3d))

## [2.35.4](https://github.com/anvilproject/anvil-portal/compare/v2.35.3...v2.35.4) (2026-07-21)


### Content

* add anvil quarterly data pre-release (aug/sep) ([#4048](https://github.com/anvilproject/anvil-portal/issues/4048)) ([#4049](https://github.com/anvilproject/anvil-portal/issues/4049)) ([bdbc2cd](https://github.com/anvilproject/anvil-portal/commit/bdbc2cd2a19ebacec39e00aab02d5b8fba6c3425))
* add anvil101 virtual workshop ([#4043](https://github.com/anvilproject/anvil-portal/issues/4043)) ([#4047](https://github.com/anvilproject/anvil-portal/issues/4047)) ([ba20a2a](https://github.com/anvilproject/anvil-portal/commit/ba20a2a3a84ddd80ccd109515e493a19d5ab427b))


### Build System

* read node version from .nvmrc in deploy scripts ([#4044](https://github.com/anvilproject/anvil-portal/issues/4044)) ([5cbbd8a](https://github.com/anvilproject/anvil-portal/commit/5cbbd8a84dbc812dd20ba074b330a04cfa12fd69))
* read node version from .nvmrc in deploy scripts ([#4045](https://github.com/anvilproject/anvil-portal/issues/4045)) ([5cbbd8a](https://github.com/anvilproject/anvil-portal/commit/5cbbd8a84dbc812dd20ba074b330a04cfa12fd69))

## [2.35.3](https://github.com/anvilproject/anvil-portal/compare/v2.35.2...v2.35.3) (2026-07-15)


### Continuous Integration

* pin github actions by commit sha at current versions ([#4038](https://github.com/anvilproject/anvil-portal/issues/4038)) ([c3ea70c](https://github.com/anvilproject/anvil-portal/commit/c3ea70ccd571819e33c03f127e0df5a54adb1b8b))
* pin github actions by commit sha at current versions ([#4040](https://github.com/anvilproject/anvil-portal/issues/4040)) ([c3ea70c](https://github.com/anvilproject/anvil-portal/commit/c3ea70ccd571819e33c03f127e0df5a54adb1b8b))

## [2.35.2](https://github.com/anvilproject/anvil-portal/compare/v2.35.1...v2.35.2) (2026-07-14)


### Bug Fixes

* remove dead galaxy chat link from help page [#3988](https://github.com/anvilproject/anvil-portal/issues/3988) ([#3989](https://github.com/anvilproject/anvil-portal/issues/3989)) ([84ce250](https://github.com/anvilproject/anvil-portal/commit/84ce2508e5d9e46d6de3b707ed66611a2662e88c))


### Chores

* **deps:** bump the all-updates group across 1 directory with 26 updates ([#4020](https://github.com/anvilproject/anvil-portal/issues/4020)) ([38a63a0](https://github.com/anvilproject/anvil-portal/commit/38a63a059e2c62779d5d5a562fc65f91df988414))
* upgrade to next.js 16 + new findable-ui major (phase 2 from findable-ui[#952](https://github.com/anvilproject/anvil-portal/issues/952)) ([#3980](https://github.com/anvilproject/anvil-portal/issues/3980)) ([#3992](https://github.com/anvilproject/anvil-portal/issues/3992)) ([44c2c5f](https://github.com/anvilproject/anvil-portal/commit/44c2c5fbdfe1c6984c12db5a54a3315dac476ea0))


### Content

* add/revise data security faq entries ([#3995](https://github.com/anvilproject/anvil-portal/issues/3995)) ([#4033](https://github.com/anvilproject/anvil-portal/issues/4033)) ([2bcc1fb](https://github.com/anvilproject/anvil-portal/commit/2bcc1fbcb4b13eef011be5c22d401af78a678c7e))
* revise requesting data access page ([#3994](https://github.com/anvilproject/anvil-portal/issues/3994)) ([#4034](https://github.com/anvilproject/anvil-portal/issues/4034)) ([99a21c8](https://github.com/anvilproject/anvil-portal/commit/99a21c895c605f2bf7f98e5181b525f0d4e5bcea))


### Documentation

* Update Learn card title/subtext ([#3996](https://github.com/anvilproject/anvil-portal/issues/3996)) ([#3997](https://github.com/anvilproject/anvil-portal/issues/3997)) ([d26e6f0](https://github.com/anvilproject/anvil-portal/commit/d26e6f03379c6abe2fc576e73b558738de55d52e))


### Code Refactoring

* remove react-hooks v7 eslint-disable suppressions ([#3991](https://github.com/anvilproject/anvil-portal/issues/3991)) ([#3993](https://github.com/anvilproject/anvil-portal/issues/3993)) ([61119b7](https://github.com/anvilproject/anvil-portal/commit/61119b7f8e5ef73bd8d17e531137155e98acff4a))


### Continuous Integration

* fix dependabot assignee username casing [#3998](https://github.com/anvilproject/anvil-portal/issues/3998) ([#4026](https://github.com/anvilproject/anvil-portal/issues/4026)) ([8d6beff](https://github.com/anvilproject/anvil-portal/commit/8d6beff5cb8d68784e15cf0fbec1df42449265fd))
* group dependabot minor/patch updates into monthly PRs [#3998](https://github.com/anvilproject/anvil-portal/issues/3998) ([#3999](https://github.com/anvilproject/anvil-portal/issues/3999)) ([153a667](https://github.com/anvilproject/anvil-portal/commit/153a66786ac2d2405d5873a33ded63924471d0cf))
* group dependabot pip updates into a single PR per directory [#3998](https://github.com/anvilproject/anvil-portal/issues/3998) ([#4017](https://github.com/anvilproject/anvil-portal/issues/4017)) ([d0b4ccc](https://github.com/anvilproject/anvil-portal/commit/d0b4ccc9447d526384c85a73937a6cfd9a9d5bf3))
* upgrade release-please-action from v4 to v5 ([#4035](https://github.com/anvilproject/anvil-portal/issues/4035)) ([02f7438](https://github.com/anvilproject/anvil-portal/commit/02f7438b6f312066d58eed3af71175d7118fba30))
* upgrade release-please-action from v4 to v5 ([#4036](https://github.com/anvilproject/anvil-portal/issues/4036)) ([02f7438](https://github.com/anvilproject/anvil-portal/commit/02f7438b6f312066d58eed3af71175d7118fba30))

## [2.35.1](https://github.com/anvilproject/anvil-portal/compare/v2.35.0...v2.35.1) (2026-06-19)


### Content

* update seqr homepage link to new news article ([#3986](https://github.com/anvilproject/anvil-portal/issues/3986)) ([8f5f1ce](https://github.com/anvilproject/anvil-portal/commit/8f5f1cea0051c9aeb56fd8d99e74682c480a3579))

## [2.35.0](https://github.com/anvilproject/anvil-portal/compare/v2.34.0...v2.35.0) (2026-06-16)


### Features

* add bot traffic filtering and engaged sessions metric ([#3974](https://github.com/anvilproject/anvil-portal/issues/3974)) ([cd9f9a2](https://github.com/anvilproject/anvil-portal/commit/cd9f9a2f54d2f88c0f1e7bf596bad71c1952eb37))


### Bug Fixes

* og image not rendering in slack unfurls — replace with transparent-canvas asset ([#3971](https://github.com/anvilproject/anvil-portal/issues/3971)) ([#3972](https://github.com/anvilproject/anvil-portal/issues/3972)) ([6a6ccb6](https://github.com/anvilproject/anvil-portal/commit/6a6ccb68aaa7cd1243bd2a2274aba6e310118e0d))
* slack link unfurls on anvilproject.org missing og image ([#3968](https://github.com/anvilproject/anvil-portal/issues/3968)) ([#3969](https://github.com/anvilproject/anvil-portal/issues/3969)) ([2bcc8b5](https://github.com/anvilproject/anvil-portal/commit/2bcc8b5c1c33c29ea731e66cc25df186b3f0ed6b))


### Chores

* add robots.txt for bot crawl protection ([#3965](https://github.com/anvilproject/anvil-portal/issues/3965)) ([b33e4db](https://github.com/anvilproject/anvil-portal/commit/b33e4db14f2a3911fe8dae220a17381529a68a8e))
* add robots.txt for bot crawl protection [#3964](https://github.com/anvilproject/anvil-portal/issues/3964) ([b33e4db](https://github.com/anvilproject/anvil-portal/commit/b33e4db14f2a3911fe8dae220a17381529a68a8e))
* update analytics to May 2026 ([#3978](https://github.com/anvilproject/anvil-portal/issues/3978)) ([344c957](https://github.com/anvilproject/anvil-portal/commit/344c957194f70d71ef70d957dfbd6180a0135b05))
* update analytics to May 2026 [#3975](https://github.com/anvilproject/anvil-portal/issues/3975) ([344c957](https://github.com/anvilproject/anvil-portal/commit/344c957194f70d71ef70d957dfbd6180a0135b05))


### Content

* add images for seqr news article [#3977](https://github.com/anvilproject/anvil-portal/issues/3977) ([#3977](https://github.com/anvilproject/anvil-portal/issues/3977)) ([0cf6fea](https://github.com/anvilproject/anvil-portal/commit/0cf6fea4d6f9266568503ca06861f985a0f3dd43))
* add seqr news article [#3979](https://github.com/anvilproject/anvil-portal/issues/3979) ([#3979](https://github.com/anvilproject/anvil-portal/issues/3979)) ([88ebee1](https://github.com/anvilproject/anvil-portal/commit/88ebee19edfaad1549dfc81ecd0fdcfce94a3b36))
* replace seqr news article images with higher resolution versions [#3981](https://github.com/anvilproject/anvil-portal/issues/3981) ([#3981](https://github.com/anvilproject/anvil-portal/issues/3981)) ([3501369](https://github.com/anvilproject/anvil-portal/commit/3501369b197b71ea6a49d9b31f43d7f09ba3cfcc))
* update seqr news article text [#3982](https://github.com/anvilproject/anvil-portal/issues/3982) ([#3982](https://github.com/anvilproject/anvil-portal/issues/3982)) ([5b89fbd](https://github.com/anvilproject/anvil-portal/commit/5b89fbd213adf745860da21c8290cda6409a823e))

## [2.34.0](https://github.com/anvilproject/anvil-portal/compare/v2.33.0...v2.34.0) (2026-05-20)


### Features

* add 3-month freshness window and persistent flag ([#3961](https://github.com/anvilproject/anvil-portal/issues/3961)) ([#3962](https://github.com/anvilproject/anvil-portal/issues/3962)) ([67881ca](https://github.com/anvilproject/anvil-portal/commit/67881ca4f776005d5ceabd410873d4958f367ca5))
* replace landscape og image with brand icon ([#3959](https://github.com/anvilproject/anvil-portal/issues/3959)) ([#3960](https://github.com/anvilproject/anvil-portal/issues/3960)) ([e9fdbdd](https://github.com/anvilproject/anvil-portal/commit/e9fdbddc1e9ceeec180e6e0626de9757c904d58d))


### Chores

* update static analytics to April 2026 ([#3952](https://github.com/anvilproject/anvil-portal/issues/3952)) ([e1fede3](https://github.com/anvilproject/anvil-portal/commit/e1fede36bdad375555b919a888122752435529cd))
* update static analytics to April 2026 ([#3953](https://github.com/anvilproject/anvil-portal/issues/3953)) ([e1fede3](https://github.com/anvilproject/anvil-portal/commit/e1fede36bdad375555b919a888122752435529cd))


### Content

* replace ACC 2026 image with higher resolution version ([#3954](https://github.com/anvilproject/anvil-portal/issues/3954)) ([#3955](https://github.com/anvilproject/anvil-portal/issues/3955)) ([767d6e5](https://github.com/anvilproject/anvil-portal/commit/767d6e5851b063171a1d894e6344e8b5d84ce8e1))
* update consortium data access guidelines to v3 ([#3963](https://github.com/anvilproject/anvil-portal/issues/3963)) ([#3966](https://github.com/anvilproject/anvil-portal/issues/3966)) ([8956204](https://github.com/anvilproject/anvil-portal/commit/895620408e57fb09fce497a81349e772d7bb8129))

## [2.33.0](https://github.com/anvilproject/anvil-portal/compare/v2.32.0...v2.33.0) (2026-05-06)


### Features

* add static analytics site generator for AnVIL Portal ([#3947](https://github.com/anvilproject/anvil-portal/issues/3947)) ([9e455b9](https://github.com/anvilproject/anvil-portal/commit/9e455b95cd9512d360c2ac1ee56420f1fb79b627))


### Content

* add hotel booking links to ACC 2026 event page ([#3949](https://github.com/anvilproject/anvil-portal/issues/3949)) ([#3951](https://github.com/anvilproject/anvil-portal/issues/3951)) ([b78a80d](https://github.com/anvilproject/anvil-portal/commit/b78a80dd866625a54785767d63281e15b9c594a7))
* update acc 2026 event page and carousel ([#3949](https://github.com/anvilproject/anvil-portal/issues/3949)) ([#3950](https://github.com/anvilproject/anvil-portal/issues/3950)) ([5d91223](https://github.com/anvilproject/anvil-portal/commit/5d91223370fd278bfad1b3ef11d8e3d52ba3d76b))

## [2.32.0](https://github.com/anvilproject/anvil-portal/compare/v2.31.2...v2.32.0) (2026-05-01)


### Features

* add open graph and twitter meta tags for rich link sharing ([#3944](https://github.com/anvilproject/anvil-portal/issues/3944)) ([#3945](https://github.com/anvilproject/anvil-portal/issues/3945)) ([65c2813](https://github.com/anvilproject/anvil-portal/commit/65c2813c3782fbfed9de8e4bb7b81ee162f926ba))


### Bug Fixes

* move explorestprovider inside errorboundary to prevent crash loop ([#3937](https://github.com/anvilproject/anvil-portal/issues/3937)) ([dbec1ae](https://github.com/anvilproject/anvil-portal/commit/dbec1aed59259660f42134c2dda1e4930f7e9ef7))
* revert ExploreStateProvider outside ErrorBoundary and upgrade findable-ui to v51.1.0 ([#3939](https://github.com/anvilproject/anvil-portal/issues/3939)) ([31bb4d6](https://github.com/anvilproject/anvil-portal/commit/31bb4d6f3ce1301c04d316297b8938475d678f27))


### Content

* add news page and carousel card for anvil free genomic datasets on aws ([#3940](https://github.com/anvilproject/anvil-portal/issues/3940)) ([#3941](https://github.com/anvilproject/anvil-portal/issues/3941)) ([0cc1814](https://github.com/anvilproject/anvil-portal/commit/0cc1814d7c48f31be543ac112eeaa433a4cb4346))
* refresh anvil citations data ([#3930](https://github.com/anvilproject/anvil-portal/issues/3930)) ([#3934](https://github.com/anvilproject/anvil-portal/issues/3934)) ([7957ee9](https://github.com/anvilproject/anvil-portal/commit/7957ee942c8840df4025c57fa9cc2027e69842b0))
* update free datasets news with dataset list, filter link, and highlight box ([#3942](https://github.com/anvilproject/anvil-portal/issues/3942)) ([#3943](https://github.com/anvilproject/anvil-portal/issues/3943)) ([93f0c9c](https://github.com/anvilproject/anvil-portal/commit/93f0c9c5822996a490524d6b97f11e5c582fed16))

## [2.31.2](https://github.com/anvilproject/anvil-portal/compare/v2.31.1...v2.31.2) (2026-04-22)


### Bug Fixes

* update ncpi-acc.org references to ncpi-data.org ([#3929](https://github.com/anvilproject/anvil-portal/issues/3929)) ([#3933](https://github.com/anvilproject/anvil-portal/issues/3933)) ([61f79d9](https://github.com/anvilproject/anvil-portal/commit/61f79d999e75dfd9325199b0cfc59f1c0b45c75e))


### Chores

* enable `prettier-plugin-organize-imports` ([#3927](https://github.com/anvilproject/anvil-portal/issues/3927)) ([#3928](https://github.com/anvilproject/anvil-portal/issues/3928)) ([077d51e](https://github.com/anvilproject/anvil-portal/commit/077d51e8f4c889be0519418e1d578acb3086374e))
* upgrade findable-ui to 50.7.0 and run npm audit fix ([#3924](https://github.com/anvilproject/anvil-portal/issues/3924)) ([9f8919b](https://github.com/anvilproject/anvil-portal/commit/9f8919bc91ba6504af43bbab41dc1222be26a51e))
* upgrade findable-ui to 50.7.0 and run npm audit fix ([#3925](https://github.com/anvilproject/anvil-portal/issues/3925)) ([9f8919b](https://github.com/anvilproject/anvil-portal/commit/9f8919bc91ba6504af43bbab41dc1222be26a51e))
* upgrade findable-ui to 51.0.1, remove next-auth, and run npm audit fix ([#3931](https://github.com/anvilproject/anvil-portal/issues/3931)) ([f86d650](https://github.com/anvilproject/anvil-portal/commit/f86d650a55469b5e4fd1544c93671ad4edd07d24))
* upgrade findable-ui to 51.0.1, remove next-auth, and run npm audit fix ([#3932](https://github.com/anvilproject/anvil-portal/issues/3932)) ([f86d650](https://github.com/anvilproject/anvil-portal/commit/f86d650a55469b5e4fd1544c93671ad4edd07d24))

## [2.31.1](https://github.com/anvilproject/anvil-portal/compare/v2.31.0...v2.31.1) (2026-04-08)


### Content

* add anvil open-access data news to home page carousel ([#3922](https://github.com/anvilproject/anvil-portal/issues/3922)) ([d457a3b](https://github.com/anvilproject/anvil-portal/commit/d457a3b758234e42145d93d7a0d742a894fb521a))

## [2.31.0](https://github.com/anvilproject/anvil-portal/compare/v2.30.1...v2.31.0) (2026-04-07)


### Features

* move pre-release notification to release page ([#3918](https://github.com/anvilproject/anvil-portal/issues/3918)) ([c56ab06](https://github.com/anvilproject/anvil-portal/commit/c56ab06da7bda752b1f9f25de2c3dc724f0940f0))


### Content

* add anvil open-access data aws registry news article ([#3919](https://github.com/anvilproject/anvil-portal/issues/3919)) ([#3920](https://github.com/anvilproject/anvil-portal/issues/3920)) ([571184f](https://github.com/anvilproject/anvil-portal/commit/571184f06bdb43cb1800802dcfda5f6dc75d83aa))
* add March 2026 release to carousel ([#3912](https://github.com/anvilproject/anvil-portal/issues/3912)) ([4b041ea](https://github.com/anvilproject/anvil-portal/commit/4b041eaae799839657e6a86a4b9eb8944f94328f))
* add March 2026 release to carousel [#3910](https://github.com/anvilproject/anvil-portal/issues/3910) ([4b041ea](https://github.com/anvilproject/anvil-portal/commit/4b041eaae799839657e6a86a4b9eb8944f94328f))
* update homepage stats ([#3914](https://github.com/anvilproject/anvil-portal/issues/3914)) ([c081db9](https://github.com/anvilproject/anvil-portal/commit/c081db9e6f4984d1f88762117ca6c5050383f7d8))
* update homepage stats [#3911](https://github.com/anvilproject/anvil-portal/issues/3911) ([c081db9](https://github.com/anvilproject/anvil-portal/commit/c081db9e6f4984d1f88762117ca6c5050383f7d8))
* update RAS banner text ([#3916](https://github.com/anvilproject/anvil-portal/issues/3916)) ([31fb349](https://github.com/anvilproject/anvil-portal/commit/31fb349836ddff52f33fa36bc705fd4c8e3d6519))
* update RAS banner text [#3915](https://github.com/anvilproject/anvil-portal/issues/3915) ([31fb349](https://github.com/anvilproject/anvil-portal/commit/31fb349836ddff52f33fa36bc705fd4c8e3d6519))

## [2.30.1](https://github.com/anvilproject/anvil-portal/compare/v2.30.0...v2.30.1) (2026-03-26)


### Bug Fixes

* typos in learn/data-submitters/submission-guide (multiple pages) ([#3866](https://github.com/anvilproject/anvil-portal/issues/3866)) ([#3904](https://github.com/anvilproject/anvil-portal/issues/3904)) ([7adcba1](https://github.com/anvilproject/anvil-portal/commit/7adcba1a422357379ee9d0f628dfddd44ca521af))


### Content

* add May 2026 pre-release announcement ([#3908](https://github.com/anvilproject/anvil-portal/issues/3908)) ([2afd77e](https://github.com/anvilproject/anvil-portal/commit/2afd77ea7d91b090f215b9ed4921173646b7b2ff))
* add May 2026 pre-release announcement [#3907](https://github.com/anvilproject/anvil-portal/issues/3907) ([2afd77e](https://github.com/anvilproject/anvil-portal/commit/2afd77ea7d91b090f215b9ed4921173646b7b2ff))

## [2.30.0](https://github.com/anvilproject/anvil-portal/compare/v2.29.1...v2.30.0) (2026-03-09)


### Features

* add new link type to data additions footer ([#3900](https://github.com/anvilproject/anvil-portal/issues/3900)) ([#3901](https://github.com/anvilproject/anvil-portal/issues/3901)) ([13370fb](https://github.com/anvilproject/anvil-portal/commit/13370fb23507aadd91da003f784c7afbe3bf7ab3))
* sort citations by publication date ([#3890](https://github.com/anvilproject/anvil-portal/issues/3890)) ([#3891](https://github.com/anvilproject/anvil-portal/issues/3891)) ([e57e66a](https://github.com/anvilproject/anvil-portal/commit/e57e66a75e63157d651ff2d91de3eb9b8cd5805c))


### Bug Fixes

* make DepMap blog link relative in March release notes ([#3903](https://github.com/anvilproject/anvil-portal/issues/3903)) ([c6b3799](https://github.com/anvilproject/anvil-portal/commit/c6b3799654eede04de8031fd7358726e1378522e))
* make DepMap blog link relative in March release notes [#3898](https://github.com/anvilproject/anvil-portal/issues/3898) ([c6b3799](https://github.com/anvilproject/anvil-portal/commit/c6b3799654eede04de8031fd7358726e1378522e))


### Content

* add DepMap data release news article ([#3896](https://github.com/anvilproject/anvil-portal/issues/3896)) ([28294b8](https://github.com/anvilproject/anvil-portal/commit/28294b8f0a10dcb099f962826d995ee66f554362))
* add March 2026 data release [#3898](https://github.com/anvilproject/anvil-portal/issues/3898) ([#3899](https://github.com/anvilproject/anvil-portal/issues/3899)) ([90f2891](https://github.com/anvilproject/anvil-portal/commit/90f289133f453ec66e9ab0fb007d52a26ddb982a))

## [2.29.1](https://github.com/anvilproject/anvil-portal/compare/v2.29.0...v2.29.1) (2026-02-27)


### Content

* update RAS banner ([#3892](https://github.com/anvilproject/anvil-portal/issues/3892)) ([#3893](https://github.com/anvilproject/anvil-portal/issues/3893)) ([034ede3](https://github.com/anvilproject/anvil-portal/commit/034ede38eaa7db1c5c96aa8a8ae3126d0fcc1da2))

## [2.29.0](https://github.com/anvilproject/anvil-portal/compare/v2.28.0...v2.29.0) (2026-02-19)


### Features

* add ras banner ([#3887](https://github.com/anvilproject/anvil-portal/issues/3887)) ([#3888](https://github.com/anvilproject/anvil-portal/issues/3888)) ([f1969ad](https://github.com/anvilproject/anvil-portal/commit/f1969adb425b98e9eb08b268d7622d4b5bc393b3))

## [2.28.0](https://github.com/anvilproject/anvil-portal/compare/v2.27.0...v2.28.0) (2026-02-17)


### Features

* sort citation by years chart in descending order ([#3885](https://github.com/anvilproject/anvil-portal/issues/3885)) ([#3886](https://github.com/anvilproject/anvil-portal/issues/3886)) ([16249fc](https://github.com/anvilproject/anvil-portal/commit/16249fcfc0080d212bfc066ebd6ff239be2dfcaf))


### Chores

* update findable-ui to latest ([#3882](https://github.com/anvilproject/anvil-portal/issues/3882)) ([#3883](https://github.com/anvilproject/anvil-portal/issues/3883)) ([0c8c067](https://github.com/anvilproject/anvil-portal/commit/0c8c0678ad260ed2783fb6929067bd98b9389b38))

## [2.27.0](https://github.com/anvilproject/anvil-portal/compare/v2.26.1...v2.27.0) (2026-02-10)


### Features

* add citations entity page ([#3879](https://github.com/anvilproject/anvil-portal/issues/3879)) ([#3880](https://github.com/anvilproject/anvil-portal/issues/3880)) ([d526422](https://github.com/anvilproject/anvil-portal/commit/d52642279b2626d85e84caeda4c63e2d342e88ff))

## [2.26.1](https://github.com/anvilproject/anvil-portal/compare/v2.26.0...v2.26.1) (2026-02-06)


### Content

* fixed guide link in README [#3878](https://github.com/anvilproject/anvil-portal/issues/3878) ([#3878](https://github.com/anvilproject/anvil-portal/issues/3878)) ([5328a47](https://github.com/anvilproject/anvil-portal/commit/5328a47805939553257f6f262ed645a63dd19360))
* updated dates on anvil2026-community-conference [#3876](https://github.com/anvilproject/anvil-portal/issues/3876) ([6bcd7b5](https://github.com/anvilproject/anvil-portal/commit/6bcd7b5e5a0c0df63b04e77ffc13af29357e9abc))

## [2.26.0](https://github.com/anvilproject/anvil-portal/compare/v2.25.2...v2.26.0) (2026-01-26)


### Features

* update release notes to card format ([#3865](https://github.com/anvilproject/anvil-portal/issues/3865)) ([#3871](https://github.com/anvilproject/anvil-portal/issues/3871)) ([e1356d0](https://github.com/anvilproject/anvil-portal/commit/e1356d0eda616ff768d4a1bdd3764462ef0f7641))


### Chores

* update findable UI version to latest ([#3854](https://github.com/anvilproject/anvil-portal/issues/3854)) ([#3855](https://github.com/anvilproject/anvil-portal/issues/3855)) ([0ccb16c](https://github.com/anvilproject/anvil-portal/commit/0ccb16c65f7c0e93215befbd69acaa7c4c7ac76e))
* update findable-ui to latest ([#3872](https://github.com/anvilproject/anvil-portal/issues/3872)) ([#3873](https://github.com/anvilproject/anvil-portal/issues/3873)) ([a430910](https://github.com/anvilproject/anvil-portal/commit/a430910728c078c87466477ae772486b5c65e629))


### Content

* update prepare-for-submission ([#3867](https://github.com/anvilproject/anvil-portal/issues/3867)) ([82b6941](https://github.com/anvilproject/anvil-portal/commit/82b694152a6083e3ec8c2d40a974e4faec67bac1))
* update set-up-a-data-model.mdx ([#3868](https://github.com/anvilproject/anvil-portal/issues/3868)) ([0dca7be](https://github.com/anvilproject/anvil-portal/commit/0dca7be1f892f7945d27015f6eb6ce3b9a32baa8))
* update set-up-a-data-model.mdx ([#3870](https://github.com/anvilproject/anvil-portal/issues/3870)) ([2d2b824](https://github.com/anvilproject/anvil-portal/commit/2d2b8244c7b7eca6b2ad6ca9809861e7106d33d7))

## [2.25.2](https://github.com/anvilproject/anvil-portal/compare/v2.25.1...v2.25.2) (2026-01-07)


### Bug Fixes

* updated month [#3859](https://github.com/anvilproject/anvil-portal/issues/3859) ([#3862](https://github.com/anvilproject/anvil-portal/issues/3862)) ([e66218b](https://github.com/anvilproject/anvil-portal/commit/e66218bb8ecf3a5d2c5ea8fbb2148646258faa5a))

## [2.25.1](https://github.com/anvilproject/anvil-portal/compare/v2.25.0...v2.25.1) (2026-01-06)


### Content

* added feb pre-release [#3859](https://github.com/anvilproject/anvil-portal/issues/3859) ([#3860](https://github.com/anvilproject/anvil-portal/issues/3860)) ([6a6c66a](https://github.com/anvilproject/anvil-portal/commit/6a6c66a214668c0ddc71a57646ac475c1ff1e07a))

## [2.25.0](https://github.com/anvilproject/anvil-portal/compare/v2.24.2...v2.25.0) (2025-12-17)


### Features

* updated Explorer ref [#3851](https://github.com/anvilproject/anvil-portal/issues/3851) ([#3852](https://github.com/anvilproject/anvil-portal/issues/3852)) ([92fde81](https://github.com/anvilproject/anvil-portal/commit/92fde8180818d6aec5d742e6661cd1c31a08769f))

## [2.24.2](https://github.com/anvilproject/anvil-portal/compare/v2.24.1...v2.24.2) (2025-12-12)


### Content

* create new "why anvil" page under overview ([#3834](https://github.com/anvilproject/anvil-portal/issues/3834)) ([#3762](https://github.com/anvilproject/anvil-portal/issues/3762)) ([b52741e](https://github.com/anvilproject/anvil-portal/commit/b52741e0eea581a0f2ad10a47b01715610bee208))

## [2.24.1](https://github.com/anvilproject/anvil-portal/compare/v2.24.0...v2.24.1) (2025-12-11)


### Content

* add acc2026 event ([#3838](https://github.com/anvilproject/anvil-portal/issues/3838)) ([#3845](https://github.com/anvilproject/anvil-portal/issues/3845)) ([7557fc9](https://github.com/anvilproject/anvil-portal/commit/7557fc990f4dfd08721ceb6c4f737daf14667ab4))

## [2.24.0](https://github.com/anvilproject/anvil-portal/compare/v2.23.1...v2.24.0) (2025-12-08)


### Features

* update datasets menu item ([#3835](https://github.com/anvilproject/anvil-portal/issues/3835)) ([#3841](https://github.com/anvilproject/anvil-portal/issues/3841)) ([2461ae7](https://github.com/anvilproject/anvil-portal/commit/2461ae7fe6bdccf2d82c98ab6d8157b25f489d2e))


### Content

* updated nov release dbgap links [#3843](https://github.com/anvilproject/anvil-portal/issues/3843) ([#3844](https://github.com/anvilproject/anvil-portal/issues/3844)) ([bf2bc65](https://github.com/anvilproject/anvil-portal/commit/bf2bc65483222cf328908d48f97b33608ddf5d7b))

## [2.23.1](https://github.com/anvilproject/anvil-portal/compare/v2.23.0...v2.23.1) (2025-12-04)


### Bug Fixes

* fix release notes layout ([#3837](https://github.com/anvilproject/anvil-portal/issues/3837)) ([#3839](https://github.com/anvilproject/anvil-portal/issues/3839)) ([3866dcf](https://github.com/anvilproject/anvil-portal/commit/3866dcfb1d435e9cb79c51da7b0123ef228add16))

## [2.23.0](https://github.com/anvilproject/anvil-portal/compare/v2.22.3...v2.23.0) (2025-12-03)


### Features

* updated nov release counts [#3790](https://github.com/anvilproject/anvil-portal/issues/3790) ([#3836](https://github.com/anvilproject/anvil-portal/issues/3836)) ([02f439f](https://github.com/anvilproject/anvil-portal/commit/02f439f20cfe595052f38cb6b1671d1956c9e32a))


### Chores

* update findable-ui to latest version v46.1.3 ([#3828](https://github.com/anvilproject/anvil-portal/issues/3828)) ([#3829](https://github.com/anvilproject/anvil-portal/issues/3829)) ([5568c8c](https://github.com/anvilproject/anvil-portal/commit/5568c8c04ae2f7aa6dc3a3c5c32ac7ad378bb109))


### Code Refactoring

* refactor release notes page to use findable-ui page generation helper functions ([#3830](https://github.com/anvilproject/anvil-portal/issues/3830)) ([#3832](https://github.com/anvilproject/anvil-portal/issues/3832)) ([0380612](https://github.com/anvilproject/anvil-portal/commit/03806125313f459b25c2bb957f93ffc54584d20a))

## [2.22.3](https://github.com/anvilproject/anvil-portal/compare/v2.22.2...v2.22.3) (2025-12-02)


### Bug Fixes

* moved releases to /releases [#3825](https://github.com/anvilproject/anvil-portal/issues/3825) ([#3826](https://github.com/anvilproject/anvil-portal/issues/3826)) ([dd6d96e](https://github.com/anvilproject/anvil-portal/commit/dd6d96e4179cad19cae0d7420fd998d1c50b6b79))

## [2.22.2](https://github.com/anvilproject/anvil-portal/compare/v2.22.1...v2.22.2) (2025-12-02)


### Bug Fixes

* add fetch-tags to GitHub Actions checkout step ([fd3d3ce](https://github.com/anvilproject/anvil-portal/commit/fd3d3ce5917ca8d719c933012ff0ccd695b30189))
* fetch tags in GitHub Actions checkout for build footer versioning ([#3816](https://github.com/anvilproject/anvil-portal/issues/3816)) ([fd3d3ce](https://github.com/anvilproject/anvil-portal/commit/fd3d3ce5917ca8d719c933012ff0ccd695b30189))

## [2.22.1](https://github.com/anvilproject/anvil-portal/compare/v2.22.0...v2.22.1) (2025-12-02)


### Content

* added nov 2025 release [#3740](https://github.com/anvilproject/anvil-portal/issues/3740) ([#3817](https://github.com/anvilproject/anvil-portal/issues/3817)) ([182e052](https://github.com/anvilproject/anvil-portal/commit/182e05217d588b3a25cfdcc610f7bb7b00806a02))

## [2.22.0](https://github.com/anvilproject/anvil-portal/compare/v2.21.1...v2.22.0) (2025-12-01)


### Features

* add gregor publication to carousel ([#3800](https://github.com/anvilproject/anvil-portal/issues/3800)) ([#3802](https://github.com/anvilproject/anvil-portal/issues/3802)) ([01aaae8](https://github.com/anvilproject/anvil-portal/commit/01aaae814cb7c71295259fe456ece9ce3efab467))
* add script to generate gregor publications json ([#3764](https://github.com/anvilproject/anvil-portal/issues/3764)) ([#3801](https://github.com/anvilproject/anvil-portal/issues/3801)) ([1dd61fc](https://github.com/anvilproject/anvil-portal/commit/1dd61fc2c43a76b011cd078e341ad353d2f28b9a))
* create release notes detail page ([#3776](https://github.com/anvilproject/anvil-portal/issues/3776)) ([#3805](https://github.com/anvilproject/anvil-portal/issues/3805)) ([8b7d908](https://github.com/anvilproject/anvil-portal/commit/8b7d90845e47c1cdd7471c9d767e8dcc16b32ebc))
* create release notes landing page ([#3780](https://github.com/anvilproject/anvil-portal/issues/3780)) ([#3806](https://github.com/anvilproject/anvil-portal/issues/3806)) ([1f19d67](https://github.com/anvilproject/anvil-portal/commit/1f19d67125b026d3d1039361661d3e432c81150d))


### Bug Fixes

* fix dev deploy workflow to run after release-please completion ([#3807](https://github.com/anvilproject/anvil-portal/issues/3807)) ([#3808](https://github.com/anvilproject/anvil-portal/issues/3808)) ([5057905](https://github.com/anvilproject/anvil-portal/commit/505790502dd946ffbef527e23e5d395506b1d727))


### Content

* removed cmg data release [#3813](https://github.com/anvilproject/anvil-portal/issues/3813) ([#3814](https://github.com/anvilproject/anvil-portal/issues/3814)) ([0af7bdd](https://github.com/anvilproject/anvil-portal/commit/0af7bdd33a89a81363ba9bc5ebc163c435eada86))


### Documentation

* add CONTRIBUTING.md with guidelines for issues, PRs, and commits ([#3810](https://github.com/anvilproject/anvil-portal/issues/3810)) ([bdf4171](https://github.com/anvilproject/anvil-portal/commit/bdf41719dc721fa3be5e36af6a2f791d7795d023))

## [2.21.1](https://github.com/anvilproject/anvil-portal/compare/v2.21.0...v2.21.1) (2025-11-14)


### Content

* updated donor count [#3797](https://github.com/anvilproject/anvil-portal/issues/3797) ([#3798](https://github.com/anvilproject/anvil-portal/issues/3798)) ([04b2bad](https://github.com/anvilproject/anvil-portal/commit/04b2bada2936f5cbbda0fbe5d62a8d28e16ed7e5))
* updated title of april demo [#3787](https://github.com/anvilproject/anvil-portal/issues/3787) ([#3787](https://github.com/anvilproject/anvil-portal/issues/3787)) ([85b8fc8](https://github.com/anvilproject/anvil-portal/commit/85b8fc894383e906478693006f84aa69601ddd92))
* updated title of august demo [#3792](https://github.com/anvilproject/anvil-portal/issues/3792) ([#3792](https://github.com/anvilproject/anvil-portal/issues/3792)) ([ff80823](https://github.com/anvilproject/anvil-portal/commit/ff8082351a22cee0784dff5e7679b40fa395acf4))
* updated title of december demo [#3796](https://github.com/anvilproject/anvil-portal/issues/3796) ([#3796](https://github.com/anvilproject/anvil-portal/issues/3796)) ([e7077c2](https://github.com/anvilproject/anvil-portal/commit/e7077c2ce716aaadad76a1ff2945bee1b6476dfa))
* updated title of february demo [#3785](https://github.com/anvilproject/anvil-portal/issues/3785) ([#3785](https://github.com/anvilproject/anvil-portal/issues/3785)) ([f49be3f](https://github.com/anvilproject/anvil-portal/commit/f49be3fd07f187e3b5011a2bb385fa93fc60408f))
* updated title of january demo [#3784](https://github.com/anvilproject/anvil-portal/issues/3784) ([#3784](https://github.com/anvilproject/anvil-portal/issues/3784)) ([8c5b546](https://github.com/anvilproject/anvil-portal/commit/8c5b546b4b79bdd2131b7f46317122a102d6c801))
* updated title of july demo [#3791](https://github.com/anvilproject/anvil-portal/issues/3791) ([#3791](https://github.com/anvilproject/anvil-portal/issues/3791)) ([0da482f](https://github.com/anvilproject/anvil-portal/commit/0da482ffdcd7650b612af5c807d8e861d39490b7))
* updated title of june demo [#3789](https://github.com/anvilproject/anvil-portal/issues/3789) ([#3789](https://github.com/anvilproject/anvil-portal/issues/3789)) ([34575e9](https://github.com/anvilproject/anvil-portal/commit/34575e9aa3440122339c72f5ea0320493e08faa3))
* updated title of march demo [#3786](https://github.com/anvilproject/anvil-portal/issues/3786) ([#3786](https://github.com/anvilproject/anvil-portal/issues/3786)) ([4f04793](https://github.com/anvilproject/anvil-portal/commit/4f047937b9a8e27801359a3514619a86859d17f5))
* updated title of may demo [#3788](https://github.com/anvilproject/anvil-portal/issues/3788) ([#3788](https://github.com/anvilproject/anvil-portal/issues/3788)) ([08ff11d](https://github.com/anvilproject/anvil-portal/commit/08ff11db0997d0b93b88d91a2d85f904eec10822))
* updated title of november demo [#3795](https://github.com/anvilproject/anvil-portal/issues/3795) ([#3795](https://github.com/anvilproject/anvil-portal/issues/3795)) ([c928e18](https://github.com/anvilproject/anvil-portal/commit/c928e1811991beaa93dd4619932c398dd4f725e1))
* updated title of october demo [#3794](https://github.com/anvilproject/anvil-portal/issues/3794) ([#3794](https://github.com/anvilproject/anvil-portal/issues/3794)) ([a7eae0d](https://github.com/anvilproject/anvil-portal/commit/a7eae0de2927f463cc05272571f14d31fb18a625))
* updated title of september demo [#3793](https://github.com/anvilproject/anvil-portal/issues/3793) ([#3793](https://github.com/anvilproject/anvil-portal/issues/3793)) ([4d00242](https://github.com/anvilproject/anvil-portal/commit/4d00242a7e47343b23abb7fcd97c35c489e8abbd))

## [2.21.0](https://github.com/anvilproject/anvil-portal/compare/v2.20.0...v2.21.0) (2025-11-13)


### Features

* swap demo overlines and titles ([#3770](https://github.com/anvilproject/anvil-portal/issues/3770)) ([#3775](https://github.com/anvilproject/anvil-portal/issues/3775)) ([3aca291](https://github.com/anvilproject/anvil-portal/commit/3aca291ba5ae9e768035261241f307c4484aea6c))
* update counts on homepage ([#3709](https://github.com/anvilproject/anvil-portal/issues/3709)) ([#3766](https://github.com/anvilproject/anvil-portal/issues/3766)) ([7135068](https://github.com/anvilproject/anvil-portal/commit/7135068da9020589c85aa5092f1c5acc26d07fb2))


### Bug Fixes

* update anvil demos after feb 2026 to match previous demo content ([#3769](https://github.com/anvilproject/anvil-portal/issues/3769)) ([#3774](https://github.com/anvilproject/anvil-portal/issues/3774)) ([a3e8a78](https://github.com/anvilproject/anvil-portal/commit/a3e8a78c9373e8c52cd0fd039558e9bc3de84ce0))


### Content

* added anvil cadr news [#3777](https://github.com/anvilproject/anvil-portal/issues/3777) ([#3778](https://github.com/anvilproject/anvil-portal/issues/3778)) ([327e2af](https://github.com/anvilproject/anvil-portal/commit/327e2af815979334775255322b6f7cfbf06e8306))
* updated security page ([#3767](https://github.com/anvilproject/anvil-portal/issues/3767)) ([fa42082](https://github.com/anvilproject/anvil-portal/commit/fa42082cdd398954849be79afc6e51cd72688dae))

## [2.20.0](https://github.com/anvilproject/anvil-portal/compare/v2.19.0...v2.20.0) (2025-11-05)


### Features

* update sections on learn page ([#3744](https://github.com/anvilproject/anvil-portal/issues/3744)) ([#3755](https://github.com/anvilproject/anvil-portal/issues/3755)) ([ef70cf0](https://github.com/anvilproject/anvil-portal/commit/ef70cf0b632c16080c0184913fd338557157dbc2))


### Content

* add cmg data release on the anvil platform news ([#3747](https://github.com/anvilproject/anvil-portal/issues/3747)) ([#3759](https://github.com/anvilproject/anvil-portal/issues/3759)) ([cf60bf3](https://github.com/anvilproject/anvil-portal/commit/cf60bf395a8a87b0cd5ae1efa9bf417197c48325))
* add complex chromosomal changes involving chromosome 9 data release news ([#3748](https://github.com/anvilproject/anvil-portal/issues/3748)) ([#3760](https://github.com/anvilproject/anvil-portal/issues/3760)) ([434fa22](https://github.com/anvilproject/anvil-portal/commit/434fa22cc60bcbe9f8f5a1128ab3913c25f17fa3))
* add gregor consortium v 4 data release on anvil news ([#3745](https://github.com/anvilproject/anvil-portal/issues/3745)) ([#3757](https://github.com/anvilproject/anvil-portal/issues/3757)) ([c049c4a](https://github.com/anvilproject/anvil-portal/commit/c049c4ad602cbc26aecc3dcf9d591da04bc4f0e1))
* add release of ourhealth study on anvil news ([#3746](https://github.com/anvilproject/anvil-portal/issues/3746)) ([#3758](https://github.com/anvilproject/anvil-portal/issues/3758)) ([e958b84](https://github.com/anvilproject/anvil-portal/commit/e958b846dab34d9f8172fe919b66d47d46ad4aa1))
* remove demo code block ([#3753](https://github.com/anvilproject/anvil-portal/issues/3753)) ([#3756](https://github.com/anvilproject/anvil-portal/issues/3756)) ([2916150](https://github.com/anvilproject/anvil-portal/commit/2916150c4b42f58d755c33b34be58d68e8791d88))
* update learn section card descriptions ([#3761](https://github.com/anvilproject/anvil-portal/issues/3761)) ([#3763](https://github.com/anvilproject/anvil-portal/issues/3763)) ([f01f6b2](https://github.com/anvilproject/anvil-portal/commit/f01f6b2e3e9ab89aa3ce2b53e68404efdf564ae6))
* updated dec demo ([#3750](https://github.com/anvilproject/anvil-portal/issues/3750)) ([9491a39](https://github.com/anvilproject/anvil-portal/commit/9491a39019f871e0d4c3da12535a461049f41b51))
* updated feb demo ([#3752](https://github.com/anvilproject/anvil-portal/issues/3752)) ([7b93e34](https://github.com/anvilproject/anvil-portal/commit/7b93e34be5a9cd148d1c381eed0890e9b79b1094))
* updated jan demo ([#3751](https://github.com/anvilproject/anvil-portal/issues/3751)) ([e6c2a0d](https://github.com/anvilproject/anvil-portal/commit/e6c2a0ddca5c7cc782615a9c89d30fa118cd590b))

## [2.19.0](https://github.com/anvilproject/anvil-portal/compare/v2.18.0...v2.19.0) (2025-10-28)


### Features

* add anvil community conference 2025 report ([#3741](https://github.com/anvilproject/anvil-portal/issues/3741)) ([#3742](https://github.com/anvilproject/anvil-portal/issues/3742)) ([cc76e1f](https://github.com/anvilproject/anvil-portal/commit/cc76e1fce064136803833dba57d0af464d1d3bd4))

## [2.18.0](https://github.com/anvilproject/anvil-portal/compare/v2.17.0...v2.18.0) (2025-10-15)


### Features

* add ashg 2025 to carousel ([#3736](https://github.com/anvilproject/anvil-portal/issues/3736)) ([#3737](https://github.com/anvilproject/anvil-portal/issues/3737)) ([2ae4162](https://github.com/anvilproject/anvil-portal/commit/2ae41627558fdb842caaa936d556e6dbbb03705a))
* add handouts to ashg 2025 event ([#3735](https://github.com/anvilproject/anvil-portal/issues/3735)) ([#3738](https://github.com/anvilproject/anvil-portal/issues/3738)) ([921a7dd](https://github.com/anvilproject/anvil-portal/commit/921a7dd98cbf4c62c1e536355bda589330123fa3))

## [2.17.0](https://github.com/anvilproject/anvil-portal/compare/v2.16.3...v2.17.0) (2025-10-10)


### Features

* add anvil demos april 2026 ([#3693](https://github.com/anvilproject/anvil-portal/issues/3693)) ([#3723](https://github.com/anvilproject/anvil-portal/issues/3723)) ([697531f](https://github.com/anvilproject/anvil-portal/commit/697531fa439ca59d1c111a7fc1f4a730a5afa36a))
* add anvil demos august 2026 ([#3697](https://github.com/anvilproject/anvil-portal/issues/3697)) ([#3727](https://github.com/anvilproject/anvil-portal/issues/3727)) ([b95f380](https://github.com/anvilproject/anvil-portal/commit/b95f38074176e96f30950423d2289ecad3132173))
* add anvil demos december 2026 ([#3701](https://github.com/anvilproject/anvil-portal/issues/3701)) ([#3731](https://github.com/anvilproject/anvil-portal/issues/3731)) ([e028868](https://github.com/anvilproject/anvil-portal/commit/e02886878de59b1f4599183b6d0eed0ec0cb66e9))
* add anvil demos february 2026 ([#3691](https://github.com/anvilproject/anvil-portal/issues/3691)) ([#3721](https://github.com/anvilproject/anvil-portal/issues/3721)) ([b58765b](https://github.com/anvilproject/anvil-portal/commit/b58765b68551343d5ccd4da0bda95c4c7e503d95))
* add anvil demos january 2026 ([#3690](https://github.com/anvilproject/anvil-portal/issues/3690)) ([#3720](https://github.com/anvilproject/anvil-portal/issues/3720)) ([9addc8e](https://github.com/anvilproject/anvil-portal/commit/9addc8e7804abf3f95187785f8b8da032789b0e8))
* add anvil demos july 2026 ([#3696](https://github.com/anvilproject/anvil-portal/issues/3696)) ([#3726](https://github.com/anvilproject/anvil-portal/issues/3726)) ([a7ecd66](https://github.com/anvilproject/anvil-portal/commit/a7ecd667259ffc208c11f49501e2f84acfc201e8))
* add anvil demos june 2026 ([#3695](https://github.com/anvilproject/anvil-portal/issues/3695)) ([#3725](https://github.com/anvilproject/anvil-portal/issues/3725)) ([d309843](https://github.com/anvilproject/anvil-portal/commit/d309843f80a5fd36194c9ee90132f26e4348dd3a))
* add anvil demos march 2026 ([#3692](https://github.com/anvilproject/anvil-portal/issues/3692)) ([#3722](https://github.com/anvilproject/anvil-portal/issues/3722)) ([458f329](https://github.com/anvilproject/anvil-portal/commit/458f329e7af03074d0004d7ccac379999b59fe7e))
* add anvil demos may 2026 ([#3694](https://github.com/anvilproject/anvil-portal/issues/3694)) ([#3724](https://github.com/anvilproject/anvil-portal/issues/3724)) ([b1eb535](https://github.com/anvilproject/anvil-portal/commit/b1eb535b8e2dde37b0a49686ed29541b326f2ca3))
* add anvil demos november 2026 ([#3700](https://github.com/anvilproject/anvil-portal/issues/3700)) ([#3730](https://github.com/anvilproject/anvil-portal/issues/3730)) ([ee22eee](https://github.com/anvilproject/anvil-portal/commit/ee22eee3572a5c976e0f6734bf77324a9bc8bc1b))
* add anvil demos october 2026 ([#3699](https://github.com/anvilproject/anvil-portal/issues/3699)) ([#3729](https://github.com/anvilproject/anvil-portal/issues/3729)) ([406f075](https://github.com/anvilproject/anvil-portal/commit/406f07568778b2140a30ed5f9477589d4ac5128c))
* add anvil demos september 2026 ([#3698](https://github.com/anvilproject/anvil-portal/issues/3698)) ([#3728](https://github.com/anvilproject/anvil-portal/issues/3728)) ([8824d02](https://github.com/anvilproject/anvil-portal/commit/8824d020ffb19c750b9da109a902ca616298bd32))
* add cshl biology of genomes 2026 ([#3703](https://github.com/anvilproject/anvil-portal/issues/3703)) ([#3733](https://github.com/anvilproject/anvil-portal/issues/3733)) ([35791c8](https://github.com/anvilproject/anvil-portal/commit/35791c8384723690fe05730ffd351ae2f9df4b80))
* add cshl genome informatics 2025 ([#3702](https://github.com/anvilproject/anvil-portal/issues/3702)) ([#3732](https://github.com/anvilproject/anvil-portal/issues/3732)) ([707044e](https://github.com/anvilproject/anvil-portal/commit/707044e3456eaf219efe5a62d3efa094d781aaa2))
* block gregor pages if the feature flag is not set ([#3716](https://github.com/anvilproject/anvil-portal/issues/3716)) ([#3718](https://github.com/anvilproject/anvil-portal/issues/3718)) ([056a7da](https://github.com/anvilproject/anvil-portal/commit/056a7dae69f834c9afe1bbe82118f74b149edc87))
* set up stub site for gregor ([#3704](https://github.com/anvilproject/anvil-portal/issues/3704)) ([#3714](https://github.com/anvilproject/anvil-portal/issues/3714)) ([596a88f](https://github.com/anvilproject/anvil-portal/commit/596a88f1bbcec1171cd551d5644391eadbff6707))
* set up stub site for primed ([#3712](https://github.com/anvilproject/anvil-portal/issues/3712)) ([#3719](https://github.com/anvilproject/anvil-portal/issues/3719)) ([1d29979](https://github.com/anvilproject/anvil-portal/commit/1d29979ede37feeb67b92d1024b324a38a2d8a23))

## [2.16.3](https://github.com/anvilproject/anvil-portal/compare/v2.16.2...v2.16.3) (2025-10-03)


### Bug Fixes

* updated imputation service pri [#3689](https://github.com/anvilproject/anvil-portal/issues/3689) ([#3707](https://github.com/anvilproject/anvil-portal/issues/3707)) ([aba2a34](https://github.com/anvilproject/anvil-portal/commit/aba2a3432ffc6c5ef44260459ac1fde216221a34))

## [2.16.2](https://github.com/anvilproject/anvil-portal/compare/v2.16.1...v2.16.2) (2025-10-02)


### Content

* added imputation service to carousel [#3689](https://github.com/anvilproject/anvil-portal/issues/3689) ([#3705](https://github.com/anvilproject/anvil-portal/issues/3705)) ([e032674](https://github.com/anvilproject/anvil-portal/commit/e032674bcc2deb7630ef7fbb6473ec9e16100862))

## [2.16.1](https://github.com/anvilproject/anvil-portal/compare/v2.16.0...v2.16.1) (2025-10-01)


### Content

* added 11/25 pre-release announcement [#3687](https://github.com/anvilproject/anvil-portal/issues/3687) ([#3688](https://github.com/anvilproject/anvil-portal/issues/3688)) ([bd7c1a7](https://github.com/anvilproject/anvil-portal/commit/bd7c1a7e54f77f387b38288cad420101c3a09ab9))
* remove acc announcement form carousel and homepage featured ([#3683](https://github.com/anvilproject/anvil-portal/issues/3683)) ([#3684](https://github.com/anvilproject/anvil-portal/issues/3684)) ([6079033](https://github.com/anvilproject/anvil-portal/commit/60790334eed03e48145532ccbf849987457eaa5e))
* update consortia.mdx - 1000 Genomes Project name ([#3679](https://github.com/anvilproject/anvil-portal/issues/3679)) ([032fe1f](https://github.com/anvilproject/anvil-portal/commit/032fe1f479b0ff21ed5cab8292448172a9732bcd))

## [2.16.0](https://github.com/anvilproject/anvil-portal/compare/v2.15.3...v2.16.0) (2025-08-28)


### Features

* add anvil quarterly data release to news ([#3677](https://github.com/anvilproject/anvil-portal/issues/3677)) ([#3678](https://github.com/anvilproject/anvil-portal/issues/3678)) ([cea2761](https://github.com/anvilproject/anvil-portal/commit/cea2761bf2f86e9a251a0741f0012f35aa2651a9))


### Bug Fixes

* updated quarterly release content [#3677](https://github.com/anvilproject/anvil-portal/issues/3677) ([#3681](https://github.com/anvilproject/anvil-portal/issues/3681)) ([51ad464](https://github.com/anvilproject/anvil-portal/commit/51ad464df21249de2952d544abbaf31d063b25db))

## [2.15.3](https://github.com/anvilproject/anvil-portal/compare/v2.15.2...v2.15.3) (2025-08-26)


### Content

* added all of us + anvil event [#3664](https://github.com/anvilproject/anvil-portal/issues/3664) ([#3668](https://github.com/anvilproject/anvil-portal/issues/3668)) ([cd53ec1](https://github.com/anvilproject/anvil-portal/commit/cd53ec186cbe3e03dc720204e542e3c839d16072))
* added all of us + anvil imputation service news [#3667](https://github.com/anvilproject/anvil-portal/issues/3667) ([#3669](https://github.com/anvilproject/anvil-portal/issues/3669)) ([8812477](https://github.com/anvilproject/anvil-portal/commit/881247797c8787ff6a0851544d232d39657787e0))
* added card data release to news [#3672](https://github.com/anvilproject/anvil-portal/issues/3672) ([#3676](https://github.com/anvilproject/anvil-portal/issues/3676)) ([94839b7](https://github.com/anvilproject/anvil-portal/commit/94839b7fa9eca2e47588589b1f8c9dc3879f8214))
* added epi25 data release 4 news [#3671](https://github.com/anvilproject/anvil-portal/issues/3671) ([#3675](https://github.com/anvilproject/anvil-portal/issues/3675)) ([07df8be](https://github.com/anvilproject/anvil-portal/commit/07df8bef7e76c00574ba47edb88c5749c4dbbb5d))
* added ga4k data release to news [#3670](https://github.com/anvilproject/anvil-portal/issues/3670) ([#3673](https://github.com/anvilproject/anvil-portal/issues/3673)) ([2211fa5](https://github.com/anvilproject/anvil-portal/commit/2211fa5bf119ce30835e8e03bedfc14df6dfc447))
* update agenda and add locations anvil2025-community-conference.mdx ([#3665](https://github.com/anvilproject/anvil-portal/issues/3665)) ([ca3b952](https://github.com/anvilproject/anvil-portal/commit/ca3b952f6e85603aaa49e73de01eb8675064e04c))

## [2.15.2](https://github.com/anvilproject/anvil-portal/compare/v2.15.1...v2.15.2) (2025-08-22)


### Chores

* update findable-ui to latest v42.0.1 ([#3658](https://github.com/anvilproject/anvil-portal/issues/3658)) ([#3659](https://github.com/anvilproject/anvil-portal/issues/3659)) ([622b20a](https://github.com/anvilproject/anvil-portal/commit/622b20a1777ecc8700c9082b78af776948cfe202))

## [2.15.1](https://github.com/anvilproject/anvil-portal/compare/v2.15.0...v2.15.1) (2025-08-08)


### Content

* updates to anvil2025-community-conference.mdx ([#3656](https://github.com/anvilproject/anvil-portal/issues/3656)) ([46b898e](https://github.com/anvilproject/anvil-portal/commit/46b898e83eeacb0950267b3e6ccfecee6f2d5b2a))

## [2.15.0](https://github.com/anvilproject/anvil-portal/compare/v2.14.0...v2.15.0) (2025-08-08)


### Features

* temporarily pause auto-rotate homepage carousel ([#3653](https://github.com/anvilproject/anvil-portal/issues/3653)) ([#3654](https://github.com/anvilproject/anvil-portal/issues/3654)) ([f81d27e](https://github.com/anvilproject/anvil-portal/commit/f81d27e8d61308b2f20f801a9e12cd54414b2169))


### Content

* update marriott room block deadline anvil2025-community-conference.mdx ([#3646](https://github.com/anvilproject/anvil-portal/issues/3646)) ([cf40549](https://github.com/anvilproject/anvil-portal/commit/cf40549596b4675f7bac21c3735490961d4a5891))

## [2.14.0](https://github.com/anvilproject/anvil-portal/compare/v2.13.0...v2.14.0) (2025-08-07)


### Features

* add acc image to carousel ([#3650](https://github.com/anvilproject/anvil-portal/issues/3650)) ([#3651](https://github.com/anvilproject/anvil-portal/issues/3651)) ([fb23619](https://github.com/anvilproject/anvil-portal/commit/fb23619d4e4b8ecde7fc8a932020eceac68799e8))

## [2.13.0](https://github.com/anvilproject/anvil-portal/compare/v2.12.1...v2.13.0) (2025-08-06)


### Features

* add acc event to first item on carousel ([#3647](https://github.com/anvilproject/anvil-portal/issues/3647)) ([#3648](https://github.com/anvilproject/anvil-portal/issues/3648)) ([cd54ae0](https://github.com/anvilproject/anvil-portal/commit/cd54ae05715869a250511d695576ad2a2aa7a531))

## [2.12.1](https://github.com/anvilproject/anvil-portal/compare/v2.12.0...v2.12.1) (2025-07-31)


### Content

* add speakers, agenda to anvil2025-community-conference.mdx ([#3644](https://github.com/anvilproject/anvil-portal/issues/3644)) ([352fd65](https://github.com/anvilproject/anvil-portal/commit/352fd6560cf02ead602565b0b3f715353a5906b3))

## [2.12.0](https://github.com/anvilproject/anvil-portal/compare/v2.11.14...v2.12.0) (2025-07-28)


### Features

* gregor blog post to news ([#3639](https://github.com/anvilproject/anvil-portal/issues/3639)) ([#3641](https://github.com/anvilproject/anvil-portal/issues/3641)) ([13f19cb](https://github.com/anvilproject/anvil-portal/commit/13f19cb641a432fec336ca54ac0057316e462578))


### Chores

* update findable to v40.0.0 ([#3640](https://github.com/anvilproject/anvil-portal/issues/3640)) ([#3642](https://github.com/anvilproject/anvil-portal/issues/3642)) ([5fb5bbc](https://github.com/anvilproject/anvil-portal/commit/5fb5bbcfdfaebd2f8affa62dd3486ceb07c7990d))


### Content

* Update virtual registration & hotel links to bitly anvil2025-community-conference ([#3636](https://github.com/anvilproject/anvil-portal/issues/3636)) ([49d237c](https://github.com/anvilproject/anvil-portal/commit/49d237cdd15f7148c8362f74341fdc21aaad06b4))

## [2.11.14](https://github.com/anvilproject/anvil-portal/compare/v2.11.13...v2.11.14) (2025-07-15)


### Content

* Fixes to anvil2025-community-conference.mdx ([#3637](https://github.com/anvilproject/anvil-portal/issues/3637)) ([866cea0](https://github.com/anvilproject/anvil-portal/commit/866cea0c8b3f06ef3001102506d253ed77781f25))

## [2.11.13](https://github.com/anvilproject/anvil-portal/compare/v2.11.12...v2.11.13) (2025-07-11)


### Content

* Add registration links to anvil2025-community-conference.mdx ([#3634](https://github.com/anvilproject/anvil-portal/issues/3634)) ([cc45cdd](https://github.com/anvilproject/anvil-portal/commit/cc45cddc4d6677a6b0d77c4069d896e75bcadece))

## [2.11.12](https://github.com/anvilproject/anvil-portal/compare/v2.11.11...v2.11.12) (2025-06-11)


### Content

* fix friday start time anvil2025-community-conference.mdx ([#3630](https://github.com/anvilproject/anvil-portal/issues/3630)) ([c510283](https://github.com/anvilproject/anvil-portal/commit/c5102835c5d886af0790dcff367a6d62baa213d9))

## [2.11.11](https://github.com/anvilproject/anvil-portal/compare/v2.11.10...v2.11.11) (2025-06-06)


### Content

* add locationed & schedule to anvil2025-community-conference.mdx ([#3628](https://github.com/anvilproject/anvil-portal/issues/3628)) ([9770f86](https://github.com/anvilproject/anvil-portal/commit/9770f86582602710a34919f2a2cf180fd03af1b1))
* update requesting-data-access.mdx ([#3626](https://github.com/anvilproject/anvil-portal/issues/3626)) ([f340d30](https://github.com/anvilproject/anvil-portal/commit/f340d30c1142afb1cfb358cbaae4199ecc4c80db))

## [2.11.10](https://github.com/anvilproject/anvil-portal/compare/v2.11.9...v2.11.10) (2025-06-02)


### Content

* add cloud use statement ([#3621](https://github.com/anvilproject/anvil-portal/issues/3621)) ([7f2a4e7](https://github.com/anvilproject/anvil-portal/commit/7f2a4e7fe83c29e17ae31e0d1a75863bc61ce4bc))
* update ingesting-data.mdx ([#3623](https://github.com/anvilproject/anvil-portal/issues/3623)) ([2447bf9](https://github.com/anvilproject/anvil-portal/commit/2447bf90569be264ad1f4c8407cfed632f7810d4))
* update prepare-for-submission.mdx to clarify data supported by anvil ([#3622](https://github.com/anvilproject/anvil-portal/issues/3622)) ([35cd322](https://github.com/anvilproject/anvil-portal/commit/35cd322cbbc59b3b748f5543892eb6ee07d3d7ef))
* update qc-data.mdx with new data ingestion process ([#3624](https://github.com/anvilproject/anvil-portal/issues/3624)) ([5d84895](https://github.com/anvilproject/anvil-portal/commit/5d848955e089c17d83b30f52e73ae62baf491c83))

## [2.11.9](https://github.com/anvilproject/anvil-portal/compare/v2.11.8...v2.11.9) (2025-05-21)


### Content

* added fetch-dbgap-files [#3617](https://github.com/anvilproject/anvil-portal/issues/3617) ([#3619](https://github.com/anvilproject/anvil-portal/issues/3619)) ([20d9652](https://github.com/anvilproject/anvil-portal/commit/20d9652833c85a8810c09d77b6e397851305f651))

## [2.11.8](https://github.com/anvilproject/anvil-portal/compare/v2.11.7...v2.11.8) (2025-05-19)


### Content

* updated ACC 2025 dates [#3610](https://github.com/anvilproject/anvil-portal/issues/3610) ([#3616](https://github.com/anvilproject/anvil-portal/issues/3616)) ([00f942a](https://github.com/anvilproject/anvil-portal/commit/00f942a19a477573a0d8426c561ed2a8b34b50e1))

## [2.11.7](https://github.com/anvilproject/anvil-portal/compare/v2.11.6...v2.11.7) (2025-05-01)


### Content

* update session time start anvil2025-community-conference.mdx ([#3613](https://github.com/anvilproject/anvil-portal/issues/3613)) ([9c55d18](https://github.com/anvilproject/anvil-portal/commit/9c55d18479e9a7f425111fbf037db6bf9b6ed2a5))

## [2.11.6](https://github.com/anvilproject/anvil-portal/compare/v2.11.5...v2.11.6) (2025-04-30)


### Content

* added ACC 2025 [#3610](https://github.com/anvilproject/anvil-portal/issues/3610) ([#3611](https://github.com/anvilproject/anvil-portal/issues/3611)) ([8852413](https://github.com/anvilproject/anvil-portal/commit/88524137814d58f337dd98effd287c9924c185b9))
* fix typo in set-up-a-data-model.mdx ([#3609](https://github.com/anvilproject/anvil-portal/issues/3609)) ([deec680](https://github.com/anvilproject/anvil-portal/commit/deec68048bbc1a3b56a5d837cd323f16bb236b6d))

## [2.11.5](https://github.com/anvilproject/anvil-portal/compare/v2.11.4...v2.11.5) (2025-04-24)


### Chores

* update findable-ui to latest version v26.0.0 ([#3606](https://github.com/anvilproject/anvil-portal/issues/3606)) ([#3607](https://github.com/anvilproject/anvil-portal/issues/3607)) ([1baac7e](https://github.com/anvilproject/anvil-portal/commit/1baac7ee135c4260ed2bd54afbf0974167483435))

## [2.11.4](https://github.com/anvilproject/anvil-portal/compare/v2.11.3...v2.11.4) (2025-04-17)


### Bug Fixes

* update duos link to point directly to the anvil data library ([#3603](https://github.com/anvilproject/anvil-portal/issues/3603)) ([#3604](https://github.com/anvilproject/anvil-portal/issues/3604)) ([c454aa2](https://github.com/anvilproject/anvil-portal/commit/c454aa28eabc713e8188e2f49b8ef04d0ff2d2cd))

## [2.11.3](https://github.com/anvilproject/anvil-portal/compare/v2.11.2...v2.11.3) (2025-04-16)


### Content

* add demos playlist to anvil2025-april-demos.mdx ([#3594](https://github.com/anvilproject/anvil-portal/issues/3594)) ([7e19dda](https://github.com/anvilproject/anvil-portal/commit/7e19dda80990e8306cc0295a21747d59ab2c0e41))
* add demos playlist to anvil2025-august-demos.mdx ([#3597](https://github.com/anvilproject/anvil-portal/issues/3597)) ([391aba2](https://github.com/anvilproject/anvil-portal/commit/391aba2def8ad5f3878ec08c9cc91c9e456cb155))
* add demos playlist to anvil2025-december-demos.mdx ([#3601](https://github.com/anvilproject/anvil-portal/issues/3601)) ([ca00e1e](https://github.com/anvilproject/anvil-portal/commit/ca00e1ec08d2f7c66a560fb3fde3369fe6dc1895))
* add demos playlist to anvil2025-july-demos.mdx ([#3596](https://github.com/anvilproject/anvil-portal/issues/3596)) ([1ea3457](https://github.com/anvilproject/anvil-portal/commit/1ea3457f6e8bcf2f13aff2deb6ea71b4c9989b10))
* add demos playlist to anvil2025-may-demos.mdx ([#3593](https://github.com/anvilproject/anvil-portal/issues/3593)) ([bdc6d1b](https://github.com/anvilproject/anvil-portal/commit/bdc6d1b13bc67c343f1fd8dd354c1856bec4bda5))
* add demos playlist to anvil2025-november-demos.mdx ([#3600](https://github.com/anvilproject/anvil-portal/issues/3600)) ([14c9c9b](https://github.com/anvilproject/anvil-portal/commit/14c9c9bdefe663d3316e47caf87e24d463a0dc5a))
* add demos playlist to anvil2025-october-demos.mdx ([#3599](https://github.com/anvilproject/anvil-portal/issues/3599)) ([473bf67](https://github.com/anvilproject/anvil-portal/commit/473bf6714ba3cbb5e9dfab301f1320e95762534d))
* add demos playlist to anvil2025-september-demos.mdx ([#3598](https://github.com/anvilproject/anvil-portal/issues/3598)) ([4788d27](https://github.com/anvilproject/anvil-portal/commit/4788d2727e432304b1fd74d0cf9fee8f4bbf806a))
* add recording to anvil2025-march-demos.mdx ([#3592](https://github.com/anvilproject/anvil-portal/issues/3592)) ([1e039f3](https://github.com/anvilproject/anvil-portal/commit/1e039f3d3270579df85ebca5f717f4e114838eb3))

## [2.11.2](https://github.com/anvilproject/anvil-portal/compare/v2.11.1...v2.11.2) (2025-04-03)


### Content

* genomic variant analysis [#3589](https://github.com/anvilproject/anvil-portal/issues/3589) ([#3590](https://github.com/anvilproject/anvil-portal/issues/3590)) ([5c7c89f](https://github.com/anvilproject/anvil-portal/commit/5c7c89f853ce1d3d5a7ef530965325717c06c6cb))

## [2.11.1](https://github.com/anvilproject/anvil-portal/compare/v2.11.0...v2.11.1) (2025-03-31)


### Bug Fixes

* fix prod announcement to show repository review banner ([#3585](https://github.com/anvilproject/anvil-portal/issues/3585)) ([#3586](https://github.com/anvilproject/anvil-portal/issues/3586)) ([6b311af](https://github.com/anvilproject/anvil-portal/commit/6b311afa0f8c18f10b9a8cf254c2979225c9f264))

## [2.11.0](https://github.com/anvilproject/anvil-portal/compare/v2.10.2...v2.11.0) (2025-03-31)


### Features

* create non-dismissable banner for anvil home page ([#3582](https://github.com/anvilproject/anvil-portal/issues/3582)) ([#3583](https://github.com/anvilproject/anvil-portal/issues/3583)) ([1cd5416](https://github.com/anvilproject/anvil-portal/commit/1cd5416de58370bcf2c68312c2b21256431ebbbd))

## [2.10.2](https://github.com/anvilproject/anvil-portal/compare/v2.10.1...v2.10.2) (2025-03-26)


### Chores

* add pageviews to analytics report ([#3574](https://github.com/anvilproject/anvil-portal/issues/3574)) ([#3578](https://github.com/anvilproject/anvil-portal/issues/3578)) ([8844ae0](https://github.com/anvilproject/anvil-portal/commit/8844ae0e8041ae55b761d662305868c3c30b8aa1))
* update findable-ui to latest v22.0.0 ([#3575](https://github.com/anvilproject/anvil-portal/issues/3575)) ([#3577](https://github.com/anvilproject/anvil-portal/issues/3577)) ([9b789c9](https://github.com/anvilproject/anvil-portal/commit/9b789c9b31681d7d3545d3ff3037f6110ae8d1b7))


### Content

* fix spelling in bringing-your-own-data ([#3580](https://github.com/anvilproject/anvil-portal/issues/3580)) ([7a3426c](https://github.com/anvilproject/anvil-portal/commit/7a3426c0bf2202825af66f556cc9fe64a863a22b))

## [2.10.1](https://github.com/anvilproject/anvil-portal/compare/v2.10.0...v2.10.1) (2025-03-11)


### Content

* add als compute consortium to the anvil consortium page ([#3568](https://github.com/anvilproject/anvil-portal/issues/3568)) ([#3570](https://github.com/anvilproject/anvil-portal/issues/3570)) ([1d7c3ad](https://github.com/anvilproject/anvil-portal/commit/1d7c3ad755473c1635c294ac75f1a81fdbc37b47))
* add international fetal genomics consortium to the anvil consortium page ([#3569](https://github.com/anvilproject/anvil-portal/issues/3569)) ([#3571](https://github.com/anvilproject/anvil-portal/issues/3571)) ([c0551fa](https://github.com/anvilproject/anvil-portal/commit/c0551fa57ab2d32bf7e4980a7a37e98d27fde09c))

## [2.10.0](https://github.com/anvilproject/anvil-portal/compare/v2.9.0...v2.10.0) (2025-03-07)


### Features

* add "explore" section to homepage ([#3561](https://github.com/anvilproject/anvil-portal/issues/3561)) ([#3566](https://github.com/anvilproject/anvil-portal/issues/3566)) ([9e5b5ae](https://github.com/anvilproject/anvil-portal/commit/9e5b5ae795a9f8cb488cf5ca5d37021ad3688db1))
* replace catalog with early access studies link in header ([#3564](https://github.com/anvilproject/anvil-portal/issues/3564)) ([#3565](https://github.com/anvilproject/anvil-portal/issues/3565)) ([3ed678c](https://github.com/anvilproject/anvil-portal/commit/3ed678cd96c93bff1dfd633b0e3a017f67aa4147))
* update hero ctas ([#3562](https://github.com/anvilproject/anvil-portal/issues/3562)) ([#3567](https://github.com/anvilproject/anvil-portal/issues/3567)) ([23a78a7](https://github.com/anvilproject/anvil-portal/commit/23a78a7cdaab585699bfbef7f96e0f4382285544))


### Content

* update requesting-data-access.mdx to add GREGoR consortium ([#3559](https://github.com/anvilproject/anvil-portal/issues/3559)) ([9b78aff](https://github.com/anvilproject/anvil-portal/commit/9b78aff518d561a0e9a256870611abc4b02655f2))

## [2.9.0](https://github.com/anvilproject/anvil-portal/compare/v2.8.1...v2.9.0) (2025-02-19)


### Features

* added monthly pageviews and users to analytics sheets ([#3536](https://github.com/anvilproject/anvil-portal/issues/3536)) ([#3552](https://github.com/anvilproject/anvil-portal/issues/3552)) ([56fc8d1](https://github.com/anvilproject/anvil-portal/commit/56fc8d11fb4cfb224fa85ab91207e6e016d16ca7))


### Content

* add "Use your favorite platforms and tools" text to homepage ([#3554](https://github.com/anvilproject/anvil-portal/issues/3554)) ([#3558](https://github.com/anvilproject/anvil-portal/issues/3558)) ([e50cecf](https://github.com/anvilproject/anvil-portal/commit/e50cecf0af476ad213ed91cc73dc2c99eb7ae96a))
* add links to bringing-your-own-data.mdx ([#3557](https://github.com/anvilproject/anvil-portal/issues/3557)) ([84ca833](https://github.com/anvilproject/anvil-portal/commit/84ca833fabe03cc9f2b94ab141adc042d8c94fc5))

## [2.8.1](https://github.com/anvilproject/anvil-portal/compare/v2.8.0...v2.8.1) (2025-02-04)


### Content

* update homepage card order to place anvil components on the top row ([#3547](https://github.com/anvilproject/anvil-portal/issues/3547)) ([#3548](https://github.com/anvilproject/anvil-portal/issues/3548)) ([f66ea0a](https://github.com/anvilproject/anvil-portal/commit/f66ea0a90b727c8234be0ea9a6dec3ce4750afc3))

## [2.8.0](https://github.com/anvilproject/anvil-portal/compare/v2.7.0...v2.8.0) (2025-02-03)


### Features

* 3465 outbound links report ([#3535](https://github.com/anvilproject/anvil-portal/issues/3535)) ([d7794d5](https://github.com/anvilproject/anvil-portal/commit/d7794d505e71be7e84467756f6a2cbc54a6df77b))
* add event ASHG 2025 ([#3543](https://github.com/anvilproject/anvil-portal/issues/3543)) ([#3544](https://github.com/anvilproject/anvil-portal/issues/3544)) ([033b330](https://github.com/anvilproject/anvil-portal/commit/033b3301b886b0d589676c96ccfd559fa516241d))
* add event CSHL BoG 2025 ([#3542](https://github.com/anvilproject/anvil-portal/issues/3542)) ([#3545](https://github.com/anvilproject/anvil-portal/issues/3545)) ([6708e28](https://github.com/anvilproject/anvil-portal/commit/6708e28067e6619259a1205047a180872fab102d))
* add event GBCC2025 ([#3541](https://github.com/anvilproject/anvil-portal/issues/3541)) ([#3546](https://github.com/anvilproject/anvil-portal/issues/3546)) ([d63bb43](https://github.com/anvilproject/anvil-portal/commit/d63bb43820c9963da72f7644e8b56ef493305b08))


### Content

* add video to anvil2025-january-demos.mdx ([#3540](https://github.com/anvilproject/anvil-portal/issues/3540)) ([b5b9a89](https://github.com/anvilproject/anvil-portal/commit/b5b9a89530237719f03601538a288ab5104e6e4b))
* incremental updates to  set-up-a-data-model.mdx ([#3538](https://github.com/anvilproject/anvil-portal/issues/3538)) ([d704eb4](https://github.com/anvilproject/anvil-portal/commit/d704eb422c9e0e759b62a82148746a4f89bb5e4f))

## [2.7.0](https://github.com/anvilproject/anvil-portal/compare/v2.6.0...v2.7.0) (2025-01-23)


### Features

* anvil champions update [#3515](https://github.com/anvilproject/anvil-portal/issues/3515) ([#3521](https://github.com/anvilproject/anvil-portal/issues/3521)) ([b9f7141](https://github.com/anvilproject/anvil-portal/commit/b9f7141782ae71547460aad80d0bbb302867b2ba))
* jan 2025 demo event [#3503](https://github.com/anvilproject/anvil-portal/issues/3503) ([#3522](https://github.com/anvilproject/anvil-portal/issues/3522)) ([568072d](https://github.com/anvilproject/anvil-portal/commit/568072d5231f1c3ba2ab8a6823cef3b24706883d))


### Content

* acc 2024 conf report [#3516](https://github.com/anvilproject/anvil-portal/issues/3516) ([#3537](https://github.com/anvilproject/anvil-portal/issues/3537)) ([fe1e18d](https://github.com/anvilproject/anvil-portal/commit/fe1e18dede754d56f356affcf8c37908bb76597b))
* add March 2025 demo event [#3505](https://github.com/anvilproject/anvil-portal/issues/3505) ([#3525](https://github.com/anvilproject/anvil-portal/issues/3525)) ([5358f07](https://github.com/anvilproject/anvil-portal/commit/5358f07b4c548d65f10ac87f4eec561ecf970b7d))
* apr 2025 demo event [#3506](https://github.com/anvilproject/anvil-portal/issues/3506) ([#3526](https://github.com/anvilproject/anvil-portal/issues/3526)) ([57dcad8](https://github.com/anvilproject/anvil-portal/commit/57dcad8a0786d35997caea5b3639157831f3d93f))
* aug 2025 demo event [#3510](https://github.com/anvilproject/anvil-portal/issues/3510) ([#3530](https://github.com/anvilproject/anvil-portal/issues/3530)) ([d1f0ae3](https://github.com/anvilproject/anvil-portal/commit/d1f0ae32ea06bec85370454a6ee8cd2a71fa85b7))
* dec 2025 demo event [#3514](https://github.com/anvilproject/anvil-portal/issues/3514) ([#3534](https://github.com/anvilproject/anvil-portal/issues/3534)) ([cf03ac7](https://github.com/anvilproject/anvil-portal/commit/cf03ac7a7940c7258b14232af2a2bf48772d25a4))
* feb 2025 demo event [#3504](https://github.com/anvilproject/anvil-portal/issues/3504) ([#3524](https://github.com/anvilproject/anvil-portal/issues/3524)) ([3e8fd44](https://github.com/anvilproject/anvil-portal/commit/3e8fd4421f2c8456640050eea4e69fc61d8548f8))
* jul 2025 demo event [#3509](https://github.com/anvilproject/anvil-portal/issues/3509) ([#3529](https://github.com/anvilproject/anvil-portal/issues/3529)) ([ecfca92](https://github.com/anvilproject/anvil-portal/commit/ecfca92c68623655fae0e6e2d584048d3ff48eda))
* june 2025 demo event [#3508](https://github.com/anvilproject/anvil-portal/issues/3508) ([#3528](https://github.com/anvilproject/anvil-portal/issues/3528)) ([acf1127](https://github.com/anvilproject/anvil-portal/commit/acf112793c8baa5450c1706ee91b445c017b165a))
* mar 2025 demo event [#3505](https://github.com/anvilproject/anvil-portal/issues/3505) ([5358f07](https://github.com/anvilproject/anvil-portal/commit/5358f07b4c548d65f10ac87f4eec561ecf970b7d))
* may 2025 demo event [#3507](https://github.com/anvilproject/anvil-portal/issues/3507) ([#3527](https://github.com/anvilproject/anvil-portal/issues/3527)) ([b267812](https://github.com/anvilproject/anvil-portal/commit/b2678128a494e6dcff29cb358beeddc165019c4b))
* nov 2025 demo event [#3513](https://github.com/anvilproject/anvil-portal/issues/3513) ([#3533](https://github.com/anvilproject/anvil-portal/issues/3533)) ([339a7d3](https://github.com/anvilproject/anvil-portal/commit/339a7d3884eaa05e6861f6a1867ac6ef0ded542b))
* oct 2025 demo event [#3512](https://github.com/anvilproject/anvil-portal/issues/3512) ([#3532](https://github.com/anvilproject/anvil-portal/issues/3532)) ([ae539e6](https://github.com/anvilproject/anvil-portal/commit/ae539e6e0db873dbb7f4ddf33de0390ca41ca42a))
* sep 2025 demo event [#3511](https://github.com/anvilproject/anvil-portal/issues/3511) ([#3531](https://github.com/anvilproject/anvil-portal/issues/3531)) ([7459c6d](https://github.com/anvilproject/anvil-portal/commit/7459c6dc8e30f2dd6a8f1f634841b4bef265f16f))

## [2.6.0](https://github.com/anvilproject/anvil-portal/compare/v2.5.0...v2.6.0) (2024-12-17)


### Features

* apply strides pr text in the next site content ([#3429](https://github.com/anvilproject/anvil-portal/issues/3429)) ([#3444](https://github.com/anvilproject/anvil-portal/issues/3444)) ([040bec1](https://github.com/anvilproject/anvil-portal/commit/040bec169a8a0a14be2b05dbbb8f8d88f8d15325))
* implement learn landing page ([#3328](https://github.com/anvilproject/anvil-portal/issues/3328)) ([#3445](https://github.com/anvilproject/anvil-portal/issues/3445)) ([fed9480](https://github.com/anvilproject/anvil-portal/commit/fed948028294871b76f392063e4fb0cd2c17b575))


### Bug Fixes

* minor capitalization fix in AnVIL Champions page ([#3406](https://github.com/anvilproject/anvil-portal/issues/3406)) ([a8aa285](https://github.com/anvilproject/anvil-portal/commit/a8aa28558516015cee0ba9b7f01c8f06a4ab8e8f))


### Chores

* added analytics script to get a simple csv of outlinks ([#3202](https://github.com/anvilproject/anvil-portal/issues/3202)) ([#3374](https://github.com/anvilproject/anvil-portal/issues/3374)) ([#3217](https://github.com/anvilproject/anvil-portal/issues/3217)) ([1e45641](https://github.com/anvilproject/anvil-portal/commit/1e45641582db3a6bb08ca1998d744c7e2c0db3af))
* update dev dependencies ([#3427](https://github.com/anvilproject/anvil-portal/issues/3427)) ([#3428](https://github.com/anvilproject/anvil-portal/issues/3428)) ([b421d54](https://github.com/anvilproject/anvil-portal/commit/b421d542357d7e5febeee74984bd0c8515245842))


### Content

* add GTEx export and download instructions ([#3459](https://github.com/anvilproject/anvil-portal/issues/3459)) ([902a333](https://github.com/anvilproject/anvil-portal/commit/902a333665f2ed08c2e0aa08dbba684f7410460c))
* added linkedin to socials ([#3460](https://github.com/anvilproject/anvil-portal/issues/3460)) ([#3461](https://github.com/anvilproject/anvil-portal/issues/3461)) ([de3b1df](https://github.com/anvilproject/anvil-portal/commit/de3b1df21176348b1c22c581974989e652e40605))

## [2.5.0](https://github.com/anvilproject/anvil-portal/compare/v2.4.0...v2.5.0) (2024-11-22)


### Features

* add gregor news ([#3385](https://github.com/anvilproject/anvil-portal/issues/3385)) ([18ff54c](https://github.com/anvilproject/anvil-portal/commit/18ff54cf2c043d6ba22ab3fa7677f8a12edebd74))
* add gtex news page ([#3384](https://github.com/anvilproject/anvil-portal/issues/3384)) ([#3388](https://github.com/anvilproject/anvil-portal/issues/3388)) ([184dd36](https://github.com/anvilproject/anvil-portal/commit/184dd36c526a95722ca1489be97f455b6ce75b49))
* add version info to footer ([#3362](https://github.com/anvilproject/anvil-portal/issues/3362)) ([#3393](https://github.com/anvilproject/anvil-portal/issues/3393)) ([dda0e3d](https://github.com/anvilproject/anvil-portal/commit/dda0e3d09b0d78cbdc8d5eecf01d54ff93368fdf))
* anvil champions page ([#3283](https://github.com/anvilproject/anvil-portal/issues/3283)) ([#3395](https://github.com/anvilproject/anvil-portal/issues/3395)) ([d1e6e51](https://github.com/anvilproject/anvil-portal/commit/d1e6e516545176f0e79327706a84726de7472cf7))
* gregor release news article ([#3385](https://github.com/anvilproject/anvil-portal/issues/3385)) ([#3396](https://github.com/anvilproject/anvil-portal/issues/3396)) ([18ff54c](https://github.com/anvilproject/anvil-portal/commit/18ff54cf2c043d6ba22ab3fa7677f8a12edebd74))


### Bug Fixes

* append newline before other content in `set-version.sh` ([#3387](https://github.com/anvilproject/anvil-portal/issues/3387)) ([#3394](https://github.com/anvilproject/anvil-portal/issues/3394)) ([5882427](https://github.com/anvilproject/anvil-portal/commit/58824278051224ca6c709b57bccf81980d565e9d))
* champions styles ([#3283](https://github.com/anvilproject/anvil-portal/issues/3283)) ([#3397](https://github.com/anvilproject/anvil-portal/issues/3397)) ([b6c1e4a](https://github.com/anvilproject/anvil-portal/commit/b6c1e4a70b92e198e403cf533ed5f2e47726c1b8))


### Chores

* upgrade findable-ui to 15.0.0 ([#3364](https://github.com/anvilproject/anvil-portal/issues/3364)) ([#3383](https://github.com/anvilproject/anvil-portal/issues/3383)) ([1efd825](https://github.com/anvilproject/anvil-portal/commit/1efd825bea3f3aa1cf8363ba55dc65dea18c1985))


### Content

* added PRIMED carousel card ([#3402](https://github.com/anvilproject/anvil-portal/issues/3402)) ([#3403](https://github.com/anvilproject/anvil-portal/issues/3403)) ([81034d3](https://github.com/anvilproject/anvil-portal/commit/81034d3cfdc884ad35d9d5cf83645cb44ac47110))
* removed AnVIl Community Conference card ([#3377](https://github.com/anvilproject/anvil-portal/issues/3377)) ([#3378](https://github.com/anvilproject/anvil-portal/issues/3378)) ([efd96db](https://github.com/anvilproject/anvil-portal/commit/efd96dbc32b8b21ffc38a06cc5775150b45703ca))

## [2.4.0](https://github.com/anvilproject/anvil-portal/compare/v2.3.0...v2.4.0) (2024-11-17)


### Features

* add version info to environment ([#3360](https://github.com/anvilproject/anvil-portal/issues/3360)) ([#3361](https://github.com/anvilproject/anvil-portal/issues/3361)) ([3f337fd](https://github.com/anvilproject/anvil-portal/commit/3f337fdcc6f1b5d1ec3752321587258eefd92de5))


### Bug Fixes

* remove pat from release-please action ([#3365](https://github.com/anvilproject/anvil-portal/issues/3365)) ([#3367](https://github.com/anvilproject/anvil-portal/issues/3367)) ([b4f9826](https://github.com/anvilproject/anvil-portal/commit/b4f9826393b70be1e5f6ed04cc3f4a7c917403f7))


### Chores

* add commitlint and `content` commit type ([#3357](https://github.com/anvilproject/anvil-portal/issues/3357)) ([#3358](https://github.com/anvilproject/anvil-portal/issues/3358)) ([dc1b8a8](https://github.com/anvilproject/anvil-portal/commit/dc1b8a8f7581dcdc7115b48e9f10866c88259cb9))
* reinstall dependencies for latest security fixes ([#3375](https://github.com/anvilproject/anvil-portal/issues/3375)) ([#3376](https://github.com/anvilproject/anvil-portal/issues/3376)) ([dca1c92](https://github.com/anvilproject/anvil-portal/commit/dca1c92c1fc9b77a5f9f01b9549d2fdf2cf7ac5a))


### Content

* add link to instructions for downloading GTEx data to AnVIL using DUOS ([#3370](https://github.com/anvilproject/anvil-portal/issues/3370)) ([ef2e2da](https://github.com/anvilproject/anvil-portal/commit/ef2e2dac939cf77715a760f014b8458dd05224cc))
* added duos data library news page ([#3372](https://github.com/anvilproject/anvil-portal/issues/3372)) ([#3373](https://github.com/anvilproject/anvil-portal/issues/3373)) ([df57918](https://github.com/anvilproject/anvil-portal/commit/df5791890de99316579fba2cbe97d9a26be22117))
* update sunsetting-gen3-in-anvil with link to data access via DUOS ([#3371](https://github.com/anvilproject/anvil-portal/issues/3371)) ([f61f0a0](https://github.com/anvilproject/anvil-portal/commit/f61f0a0cfc9286892e9a67fa0581c8be8d9f875b))

## [2.3.0](https://github.com/anvilproject/anvil-portal/compare/v2.2.3...v2.3.0) (2024-11-08)


### Features

* add banner to dev to indicate it is a dev site ([#3147](https://github.com/anvilproject/anvil-portal/issues/3147)) ([#3349](https://github.com/anvilproject/anvil-portal/issues/3349)) ([86b150a](https://github.com/anvilproject/anvil-portal/commit/86b150a7fe2297934c03c4e3adae70fbe815fbc1))
* review youtube video implementation for insecure iframe ([#3339](https://github.com/anvilproject/anvil-portal/issues/3339)) ([#3355](https://github.com/anvilproject/anvil-portal/issues/3355)) ([185956c](https://github.com/anvilproject/anvil-portal/commit/185956c3cb07d247b84e99476a55374263e3bb2e))


### Bug Fixes

* publication and workspace cards on homepage are missing the rel="noopener noreferrer"attribute ([#3336](https://github.com/anvilproject/anvil-portal/issues/3336)) ([#3344](https://github.com/anvilproject/anvil-portal/issues/3344)) ([3cf02de](https://github.com/anvilproject/anvil-portal/commit/3cf02dee294e86618fc293594aeccff2402b3f0b))
* removed GTEx egress instructions text ([#3343](https://github.com/anvilproject/anvil-portal/issues/3343)) ([#3356](https://github.com/anvilproject/anvil-portal/issues/3356)) ([31e2db7](https://github.com/anvilproject/anvil-portal/commit/31e2db70ca40d7ffae77461fb5c28702ceddc641))

## [2.2.3](https://github.com/anvilproject/anvil-portal/compare/v2.2.2...v2.2.3) (2024-11-08)


### Chores

* updated findable-ui to v14.0.0 ([#3330](https://github.com/anvilproject/anvil-portal/issues/3330)) ([#3331](https://github.com/anvilproject/anvil-portal/issues/3331)) ([cde9bc0](https://github.com/anvilproject/anvil-portal/commit/cde9bc0f05cff7342d761f94135a0144898b83d7))

## [2.2.2](https://github.com/anvilproject/anvil-portal/compare/v2.2.1...v2.2.2) (2024-11-07)


### Bug Fixes

* Update anvil2024-community-conference to update name of scientific lead for deep learning models CoFest ([#3337](https://github.com/anvilproject/anvil-portal/issues/3337)) ([bdb2e5f](https://github.com/anvilproject/anvil-portal/commit/bdb2e5fc854b822c9e157b424064e85fdaa386cf))


### Chores

* **main:** release 2.2.1 ([#3334](https://github.com/anvilproject/anvil-portal/issues/3334)) ([ee3c9a6](https://github.com/anvilproject/anvil-portal/commit/ee3c9a6fef62047e5e8c689585cefb431829a3db))


### Continuous Integration

* add additional changelog-sections for rp ([#3332](https://github.com/anvilproject/anvil-portal/issues/3332)) ([#3333](https://github.com/anvilproject/anvil-portal/issues/3333)) ([ed142f8](https://github.com/anvilproject/anvil-portal/commit/ed142f8293218352d7ee149de2463c893e199439))

## [2.2.1](https://github.com/anvilproject/anvil-portal/compare/v2.2.0...v2.2.1) (2024-11-07)


### Bug Fixes

* update agenda anvil2024-community-conference.mdx ([#3326](https://github.com/anvilproject/anvil-portal/issues/3326)) ([9a18eac](https://github.com/anvilproject/anvil-portal/commit/9a18eacc71a2e139452d28526af78bffc0fe5e9a))
* Update anvil2024-community-conference to update name of scientific lead for deep learning models CoFest ([#3337](https://github.com/anvilproject/anvil-portal/issues/3337)) ([bdb2e5f](https://github.com/anvilproject/anvil-portal/commit/bdb2e5fc854b822c9e157b424064e85fdaa386cf))


### Chores

* **main:** release 2.2.1 ([#3327](https://github.com/anvilproject/anvil-portal/issues/3327)) ([9244f5d](https://github.com/anvilproject/anvil-portal/commit/9244f5d0b062fe4b08603cb105145b0488efd476))


### Continuous Integration

* add additional changelog-sections for rp ([#3332](https://github.com/anvilproject/anvil-portal/issues/3332)) ([#3333](https://github.com/anvilproject/anvil-portal/issues/3333)) ([ed142f8](https://github.com/anvilproject/anvil-portal/commit/ed142f8293218352d7ee149de2463c893e199439))

## [2.2.1](https://github.com/anvilproject/anvil-portal/compare/v2.2.0...v2.2.1) (2024-11-05)


### Bug Fixes

* update agenda anvil2024-community-conference.mdx ([#3326](https://github.com/anvilproject/anvil-portal/issues/3326)) ([9a18eac](https://github.com/anvilproject/anvil-portal/commit/9a18eacc71a2e139452d28526af78bffc0fe5e9a))

## [2.2.0](https://github.com/anvilproject/anvil-portal/compare/v2.1.0...v2.2.0) (2024-11-02)


### Features

* add AnVILDataSubmissionFindabilitySubsetSchema.template.xlsx link to set-up-a-data-model ([#3307](https://github.com/anvilproject/anvil-portal/issues/3307)) ([bdbf0e2](https://github.com/anvilproject/anvil-portal/commit/bdbf0e2f787874967807f4a7f18e4e9b145a8a8b))
* Add video to anvil2024-october-demos ([#3315](https://github.com/anvilproject/anvil-portal/issues/3315)) ([dabf498](https://github.com/anvilproject/anvil-portal/commit/dabf498d42720d37bfaffd562eefe4ad91faf540))
* added deprecation notice to gen3 announcement ([#3308](https://github.com/anvilproject/anvil-portal/issues/3308) [#3061](https://github.com/anvilproject/anvil-portal/issues/3061)) ([#3314](https://github.com/anvilproject/anvil-portal/issues/3314)) ([6fb4f64](https://github.com/anvilproject/anvil-portal/commit/6fb4f64b8db0fecd7bb5a685f9c743c1482c22f5))
* replaced reference to gen3 on data-access-controls ([#3309](https://github.com/anvilproject/anvil-portal/issues/3309) [#3061](https://github.com/anvilproject/anvil-portal/issues/3061)) ([#3316](https://github.com/anvilproject/anvil-portal/issues/3316)) ([e10d104](https://github.com/anvilproject/anvil-portal/commit/e10d1046ac6f977253c35c01df2a0e0416292c95))
* replaced reference to gen3 on requesting-data-access([#3410](https://github.com/anvilproject/anvil-portal/issues/3410) [#3061](https://github.com/anvilproject/anvil-portal/issues/3061)) ([#3317](https://github.com/anvilproject/anvil-portal/issues/3317)) ([cf05cdc](https://github.com/anvilproject/anvil-portal/commit/cf05cdce255d18109eba20afc675c6201cd9c1ee))
* replaced references to gen3 on setting-up-lab-accounts ([#3312](https://github.com/anvilproject/anvil-portal/issues/3312) [#3061](https://github.com/anvilproject/anvil-portal/issues/3061)) ([#3319](https://github.com/anvilproject/anvil-portal/issues/3319)) ([612a335](https://github.com/anvilproject/anvil-portal/commit/612a335cff30fa3ccee9b52a12899575ea02693f))


### Bug Fixes

* changed help link to an internal link ([#3302](https://github.com/anvilproject/anvil-portal/issues/3302)) ([#3303](https://github.com/anvilproject/anvil-portal/issues/3303)) ([a5ee0bd](https://github.com/anvilproject/anvil-portal/commit/a5ee0bda9d91cd96c4c80f500bb1070033d59aa8))

## [2.1.0](https://github.com/anvilproject/anvil-portal/compare/v2.0.0...v2.1.0) (2024-10-29)


### Features

* auto generate releases with release please ([#3264](https://github.com/anvilproject/anvil-portal/issues/3264)) ([#3291](https://github.com/anvilproject/anvil-portal/issues/3291)) ([5a080d8](https://github.com/anvilproject/anvil-portal/commit/5a080d8a8a6c5e1f4d037359b47f54fc3a04bfa7))


### Bug Fixes

* added user account info FAQ item to data-security.mdx ([#3285](https://github.com/anvilproject/anvil-portal/issues/3285)) ([#3294](https://github.com/anvilproject/anvil-portal/issues/3294)) ([2b76f54](https://github.com/anvilproject/anvil-portal/commit/2b76f54a947053b5c032d95d3264f277d9b8fa4d))
* removed email from resources-for-anvil-users.mdx ([#3286](https://github.com/anvilproject/anvil-portal/issues/3286)) ([#3295](https://github.com/anvilproject/anvil-portal/issues/3295)) ([edb5a90](https://github.com/anvilproject/anvil-portal/commit/edb5a902b50dee70355c78c3bc4611ea0159b50a))
* removed gen3 references from team.mdx ([#3292](https://github.com/anvilproject/anvil-portal/issues/3292) [#3061](https://github.com/anvilproject/anvil-portal/issues/3061)) ([#3293](https://github.com/anvilproject/anvil-portal/issues/3293)) ([079d6f0](https://github.com/anvilproject/anvil-portal/commit/079d6f0f8f9d78e38603924cfb959ece5a31f4a3))
