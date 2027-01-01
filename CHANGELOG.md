# CHANGELOG

<!-- version list -->

## v1.53.11 (2027-01-01)

### Bug Fixes

- **deps**: Update dependency i18next to v27
  ([#279](https://github.com/bartekmp/osmosmjerka/pull/279),
  [`aa16183`](https://github.com/bartekmp/osmosmjerka/commit/aa161831f084f1a8e1d3e4cec65d39dd5347565b))

### Continuous Integration

- Limit jest to 4 workers on the jenkins agent
  ([#282](https://github.com/bartekmp/osmosmjerka/pull/282),
  [`c89790b`](https://github.com/bartekmp/osmosmjerka/commit/c89790b4bc4c1cc23ea698613af495f2149ade90))


## v1.53.10 (2027-01-01)

### Chores

- **deps**: Update postgres docker tag to v19
  ([#278](https://github.com/bartekmp/osmosmjerka/pull/278),
  [`da4a43a`](https://github.com/bartekmp/osmosmjerka/commit/da4a43a1be353f0ecf8d2aa495ad67e1a62133c2))


## v1.53.9 (2027-01-01)

### Chores

- **deps**: Update actions/create-github-app-token digest to acaece7
  ([#281](https://github.com/bartekmp/osmosmjerka/pull/281),
  [`95d94bf`](https://github.com/bartekmp/osmosmjerka/commit/95d94bf73257180ad9066ba7b4135d8e876a09e5))


## v1.53.8 (2026-12-22)

### Chores

- Drop the unused npm semantic-release dependency
  ([#277](https://github.com/bartekmp/osmosmjerka/pull/277),
  [`954eee8`](https://github.com/bartekmp/osmosmjerka/commit/954eee8d6df396ce7d1397c23df2c56a352ef91f))


## v1.53.7 (2026-12-21)

### Bug Fixes

- Lint the backend with ruff in jenkins, like the rest of ci
  ([#276](https://github.com/bartekmp/osmosmjerka/pull/276),
  [`89326e0`](https://github.com/bartekmp/osmosmjerka/commit/89326e03049d311e586e95d10cb570ff4d1f983c))


## v1.53.6 (2026-12-21)

### Bug Fixes

- Build the frontend on the node the image ships
  ([#275](https://github.com/bartekmp/osmosmjerka/pull/275),
  [`34a7c4b`](https://github.com/bartekmp/osmosmjerka/commit/34a7c4b1f3e8b2c40f025620f2382326b376513f))

- Build the jenkins venv with uv on the pinned python
  ([#275](https://github.com/bartekmp/osmosmjerka/pull/275),
  [`34a7c4b`](https://github.com/bartekmp/osmosmjerka/commit/34a7c4b1f3e8b2c40f025620f2382326b376513f))

- Drive the ci language versions from the version files
  ([#275](https://github.com/bartekmp/osmosmjerka/pull/275),
  [`34a7c4b`](https://github.com/bartekmp/osmosmjerka/commit/34a7c4b1f3e8b2c40f025620f2382326b376513f))

- Let the e2e venv follow the pinned python too
  ([#275](https://github.com/bartekmp/osmosmjerka/pull/275),
  [`34a7c4b`](https://github.com/bartekmp/osmosmjerka/commit/34a7c4b1f3e8b2c40f025620f2382326b376513f))

- Read the ci language versions from the version files
  ([#275](https://github.com/bartekmp/osmosmjerka/pull/275),
  [`34a7c4b`](https://github.com/bartekmp/osmosmjerka/commit/34a7c4b1f3e8b2c40f025620f2382326b376513f))

### Chores

- Let renovate bump the language version files
  ([#275](https://github.com/bartekmp/osmosmjerka/pull/275),
  [`34a7c4b`](https://github.com/bartekmp/osmosmjerka/commit/34a7c4b1f3e8b2c40f025620f2382326b376513f))


## v1.53.5 (2026-12-21)

### Bug Fixes

- Keep serving while the database is unreachable at startup
  ([#274](https://github.com/bartekmp/osmosmjerka/pull/274),
  [`4354386`](https://github.com/bartekmp/osmosmjerka/commit/4354386d9f86ce2f82e3c09f2fc57e7c6120fc79))

- Stop the root admin falling back to a stale database hash
  ([#274](https://github.com/bartekmp/osmosmjerka/pull/274),
  [`4354386`](https://github.com/bartekmp/osmosmjerka/commit/4354386d9f86ce2f82e3c09f2fc57e7c6120fc79))


## v1.53.4 (2026-12-01)

### Chores

- **deps**: Update dependency @testing-library/jest-dom to v8
  ([#272](https://github.com/bartekmp/osmosmjerka/pull/272),
  [`412c83a`](https://github.com/bartekmp/osmosmjerka/commit/412c83ac6b578b10c0a7e9dbebd95a5296b75550))


## v1.53.3 (2026-11-09)

### Bug Fixes

- Rate limit the public share-link endpoints and cap new links
  ([#270](https://github.com/bartekmp/osmosmjerka/pull/270),
  [`5a1b8c2`](https://github.com/bartekmp/osmosmjerka/commit/5a1b8c290cf93fece2b4b8192ff4e9df9db10ba5))

### Chores

- Drop vulnerable frontend packages and audit dependencies in CI
  ([#271](https://github.com/bartekmp/osmosmjerka/pull/271),
  [`96becbe`](https://github.com/bartekmp/osmosmjerka/commit/96becbe94551329947ef75804a1137158b630f7d))

- Refresh the frontend lockfile to drop vulnerable packages
  ([#271](https://github.com/bartekmp/osmosmjerka/pull/271),
  [`96becbe`](https://github.com/bartekmp/osmosmjerka/commit/96becbe94551329947ef75804a1137158b630f7d))

### Continuous Integration

- Audit python and frontend dependencies for known vulnerabilities
  ([#271](https://github.com/bartekmp/osmosmjerka/pull/271),
  [`96becbe`](https://github.com/bartekmp/osmosmjerka/commit/96becbe94551329947ef75804a1137158b630f7d))


## v1.53.2 (2026-11-09)

### Chores

- Run the container as an unprivileged user
  ([#269](https://github.com/bartekmp/osmosmjerka/pull/269),
  [`e399e74`](https://github.com/bartekmp/osmosmjerka/commit/e399e74cf640b9a6dc070f443abe76ac7b863366))


## v1.53.1 (2026-11-09)

### Bug Fixes

- Bump the staging image tag without a kustomize round-trip
  ([#267](https://github.com/bartekmp/osmosmjerka/pull/267),
  [`ff876a6`](https://github.com/bartekmp/osmosmjerka/commit/ff876a6a3da51f3f2e1c36e550384e03a8dfbe85))


## v1.53.0 (2026-11-08)

### Features

- Add a cached /api/health endpoint for monitoring
  ([#266](https://github.com/bartekmp/osmosmjerka/pull/266),
  [`7a3f6d2`](https://github.com/bartekmp/osmosmjerka/commit/7a3f6d232b3cef6e3fc1767fe31bb94d2db34ba2))


## v1.52.1 (2026-11-08)

### Bug Fixes

- Deploy guardrails ([#265](https://github.com/bartekmp/osmosmjerka/pull/265),
  [`bcf7f12`](https://github.com/bartekmp/osmosmjerka/commit/bcf7f120cc2fdac274269b68901d96bc0479c7f5))

### Continuous Integration

- Build the release image from the version tag, not the triggering commit
  ([#265](https://github.com/bartekmp/osmosmjerka/pull/265),
  [`bcf7f12`](https://github.com/bartekmp/osmosmjerka/commit/bcf7f120cc2fdac274269b68901d96bc0479c7f5))

- Verify the cluster identity before the staging deploy
  ([#265](https://github.com/bartekmp/osmosmjerka/pull/265),
  [`bcf7f12`](https://github.com/bartekmp/osmosmjerka/commit/bcf7f120cc2fdac274269b68901d96bc0479c7f5))


## v1.52.0 (2026-11-08)

### Feature

- Upload progress ([#264](https://github.com/bartekmp/osmosmjerka/pull/264),
  [`7a073dc`](https://github.com/bartekmp/osmosmjerka/commit/7a073dc9e7541776b2dd12a17117edac5666a144))

### Features

- Upload phrases in chunks with a blocking progress dialog
  ([#264](https://github.com/bartekmp/osmosmjerka/pull/264),
  [`7a073dc`](https://github.com/bartekmp/osmosmjerka/commit/7a073dc9e7541776b2dd12a17117edac5666a144))

### Performance Improvements

- Record upload statistics in one query instead of one per phrase
  ([#264](https://github.com/bartekmp/osmosmjerka/pull/264),
  [`7a073dc`](https://github.com/bartekmp/osmosmjerka/commit/7a073dc9e7541776b2dd12a17117edac5666a144))


## v1.51.17 (2026-11-01)

### Chores

- Rebuild release
  ([`e4002d2`](https://github.com/bartekmp/osmosmjerka/commit/e4002d22a1549858057edb5ea9a91a7d9c67c6a5))


## v1.51.16 (2026-11-01)

### Bug Fixes

- Send language_set_id when clearing a language set
  ([#263](https://github.com/bartekmp/osmosmjerka/pull/263),
  [`42513ed`](https://github.com/bartekmp/osmosmjerka/commit/42513ed098daf380e88276eddf560e67cc727bd4))


## v1.51.15 (2026-11-01)

### Bug Fixes

- **deps**: Update dependency pillow to v13
  ([#260](https://github.com/bartekmp/osmosmjerka/pull/260),
  [`88fd4be`](https://github.com/bartekmp/osmosmjerka/commit/88fd4be6462bc9367ede081c9ba65a09e9ab7026))

### Chores

- **deps**: Update actions/setup-python digest to 6d4fd22
  ([#261](https://github.com/bartekmp/osmosmjerka/pull/261),
  [`45c6403`](https://github.com/bartekmp/osmosmjerka/commit/45c640363f6803524e3d81d2011e47593dfad408))

- **deps**: Update node.js to v26 ([#259](https://github.com/bartekmp/osmosmjerka/pull/259),
  [`70b631b`](https://github.com/bartekmp/osmosmjerka/commit/70b631ba5ecb74569b8dd12d9e0fdbc10b36b9e5))


## v1.51.14 (2026-11-01)

### Chores

- **deps**: Update docker base images ([#262](https://github.com/bartekmp/osmosmjerka/pull/262),
  [`f536ca8`](https://github.com/bartekmp/osmosmjerka/commit/f536ca81be3ec3b6fbe8a0570930b1dfafc91f1a))


## v1.51.13 (2026-10-21)

### Bug Fixes

- Move the admin table onto react-table v9's legacy entry
  ([`580efde`](https://github.com/bartekmp/osmosmjerka/commit/580efde5a5aeffc62a46b4fa384395cf70f8d4ab))

- **deps**: Update dependency @tanstack/react-table to v9
  ([#247](https://github.com/bartekmp/osmosmjerka/pull/247),
  [`7076cfd`](https://github.com/bartekmp/osmosmjerka/commit/7076cfdfdc3d72d1bb058289df7e9da3f3d43464))

### Chores

- Run renovate monthly and stop rebasing open PRs on every push
  ([`2b8237a`](https://github.com/bartekmp/osmosmjerka/commit/2b8237a2794050576fbeac6a2bae6477a2c783c3))

- **deps**: Update actions/create-github-app-token digest to 64ab729
  ([#257](https://github.com/bartekmp/osmosmjerka/pull/257),
  [`fbae59b`](https://github.com/bartekmp/osmosmjerka/commit/fbae59bd5de4725d5495d79c385fbfe69beb2ba1))


## v1.51.12 (2026-10-21)

### Bug Fixes

- Name psycopg2 explicitly and stop introspecting router paths
  ([#250](https://github.com/bartekmp/osmosmjerka/pull/250),
  [`2e81ce1`](https://github.com/bartekmp/osmosmjerka/commit/2e81ce1a6d492c541d13c220d130a61ec5feb646))

- **deps**: Update python dependencies ([#250](https://github.com/bartekmp/osmosmjerka/pull/250),
  [`2e81ce1`](https://github.com/bartekmp/osmosmjerka/commit/2e81ce1a6d492c541d13c220d130a61ec5feb646))


## v1.51.11 (2026-10-21)

### Chores

- **deps**: Update actions/setup-node digest to 949feb2
  ([#258](https://github.com/bartekmp/osmosmjerka/pull/258),
  [`4b161dd`](https://github.com/bartekmp/osmosmjerka/commit/4b161dd2aef44359fcd177b3e5f46e1d757f65c7))


## v1.51.10 (2026-10-08)

### Chores

- **deps**: Update docker/build-push-action digest to c3c9e26
  ([#253](https://github.com/bartekmp/osmosmjerka/pull/253),
  [`7830790`](https://github.com/bartekmp/osmosmjerka/commit/783079074a25fef0e8c1e0d2c627a369573027a0))

- **deps**: Update docker/setup-buildx-action digest to f87e599
  ([#254](https://github.com/bartekmp/osmosmjerka/pull/254),
  [`0c685fb`](https://github.com/bartekmp/osmosmjerka/commit/0c685fb845443966a229dac988891d4d9d38e3a0))

- **deps**: Update postgres:18 docker digest to 74935e7
  ([#255](https://github.com/bartekmp/osmosmjerka/pull/255),
  [`7b418fc`](https://github.com/bartekmp/osmosmjerka/commit/7b418fcb9667485840031a11f093637ff2197ffe))


## v1.51.9 (2026-10-05)

### Bug Fixes

- Keep the used-hint count across a reload
  ([#256](https://github.com/bartekmp/osmosmjerka/pull/256),
  [`f76fa10`](https://github.com/bartekmp/osmosmjerka/commit/f76fa10db15206929cd42fcb5b3e7a05f693e4d3))


## v1.51.8 (2026-09-13)

### Bug Fixes

- Bound the unauthenticated export endpoint
  ([#251](https://github.com/bartekmp/osmosmjerka/pull/251),
  [`329fd21`](https://github.com/bartekmp/osmosmjerka/commit/329fd21506d3d23dd2b6939faaa937bf8a6665e5))

- Close the security findings from the main-branch review
  ([#251](https://github.com/bartekmp/osmosmjerka/pull/251),
  [`329fd21`](https://github.com/bartekmp/osmosmjerka/commit/329fd21506d3d23dd2b6939faaa937bf8a6665e5))

- Keep internal error text out of 5xx responses
  ([#251](https://github.com/bartekmp/osmosmjerka/pull/251),
  [`329fd21`](https://github.com/bartekmp/osmosmjerka/commit/329fd21506d3d23dd2b6939faaa937bf8a6665e5))

- Raise the per-IP limits that a classroom was tripping
  ([#251](https://github.com/bartekmp/osmosmjerka/pull/251),
  [`329fd21`](https://github.com/bartekmp/osmosmjerka/commit/329fd21506d3d23dd2b6939faaa937bf8a6665e5))

- Rate limit /admin/login ([#251](https://github.com/bartekmp/osmosmjerka/pull/251),
  [`329fd21`](https://github.com/bartekmp/osmosmjerka/commit/329fd21506d3d23dd2b6939faaa937bf8a6665e5))

- Scope session deletion to the phrase set's owner
  ([#251](https://github.com/bartekmp/osmosmjerka/pull/251),
  [`329fd21`](https://github.com/bartekmp/osmosmjerka/commit/329fd21506d3d23dd2b6939faaa937bf8a6665e5))

- Stop caching error responses ([#251](https://github.com/bartekmp/osmosmjerka/pull/251),
  [`329fd21`](https://github.com/bartekmp/osmosmjerka/commit/329fd21506d3d23dd2b6939faaa937bf8a6665e5))

- Stop X-Forwarded-For spoofing and add the missing security headers
  ([#251](https://github.com/bartekmp/osmosmjerka/pull/251),
  [`329fd21`](https://github.com/bartekmp/osmosmjerka/commit/329fd21506d3d23dd2b6939faaa937bf8a6665e5))

### Chores

- **deps**: Update dependency python-multipart to v0.0.31
  ([#251](https://github.com/bartekmp/osmosmjerka/pull/251),
  [`329fd21`](https://github.com/bartekmp/osmosmjerka/commit/329fd21506d3d23dd2b6939faaa937bf8a6665e5))


## v1.51.7 (2026-09-05)

### Bug Fixes

- **deps**: Update dependency setuptools-scm to v10
  ([#248](https://github.com/bartekmp/osmosmjerka/pull/248),
  [`1d10090`](https://github.com/bartekmp/osmosmjerka/commit/1d100909e9985bbb5262d4e019bf247aaba1ef35))

### Chores

- **deps**: Update docker base images ([#249](https://github.com/bartekmp/osmosmjerka/pull/249),
  [`1e1ffa8`](https://github.com/bartekmp/osmosmjerka/commit/1e1ffa83becbe9df339c94ab637d526e0daf0456))


## v1.51.6 (2026-08-31)

### Chores

- **deps**: Update docker/setup-buildx-action digest to 37fe631
  ([#245](https://github.com/bartekmp/osmosmjerka/pull/245),
  [`f8c485f`](https://github.com/bartekmp/osmosmjerka/commit/f8c485f6cf5d18e42008ab8402e34e59d57d5508))

- **deps**: Update postgres:18 docker digest to 4ef4dbc
  ([#246](https://github.com/bartekmp/osmosmjerka/pull/246),
  [`7a9d126`](https://github.com/bartekmp/osmosmjerka/commit/7a9d1260dbd7b33ce16f7d54fe2013339892b174))


## v1.51.5 (2026-08-10)

### Chores

- **deps**: Update docker/login-action digest to dbcb813
  ([#243](https://github.com/bartekmp/osmosmjerka/pull/243),
  [`e1eea71`](https://github.com/bartekmp/osmosmjerka/commit/e1eea71f82f3d859b80ab103611608fcfba978aa))

- **deps**: Update docker/setup-buildx-action digest to bb05f3f
  ([#244](https://github.com/bartekmp/osmosmjerka/pull/244),
  [`dc953f9`](https://github.com/bartekmp/osmosmjerka/commit/dc953f9098893c2e61d6af01ddc0e419cc262d65))


## v1.51.4 (2026-08-04)

### Bug Fixes

- **deps**: Update dependency react-i18next to v17
  ([#239](https://github.com/bartekmp/osmosmjerka/pull/239),
  [`de9455c`](https://github.com/bartekmp/osmosmjerka/commit/de9455c59665793eb11e23cd88fd551397dfc9da))


## v1.51.3 (2026-08-03)

### Bug Fixes

- **deps**: Update dependency i18next to v26
  ([#238](https://github.com/bartekmp/osmosmjerka/pull/238),
  [`f9ef575`](https://github.com/bartekmp/osmosmjerka/commit/f9ef575697c2152807a987d67e80a55b917f874b))

### Chores

- **deps**: Update actions/checkout digest to 3d3c42e
  ([#242](https://github.com/bartekmp/osmosmjerka/pull/242),
  [`72a20ae`](https://github.com/bartekmp/osmosmjerka/commit/72a20ae7c89296e30eb7a04fd5302347c2172477))

- **deps**: Update dependency @testing-library/jest-dom to v7
  ([#237](https://github.com/bartekmp/osmosmjerka/pull/237),
  [`e690558`](https://github.com/bartekmp/osmosmjerka/commit/e690558ea5cc08af26f36e67500d86f11b7fc91c))


## v1.51.2 (2026-08-03)

### Chores

- **deps**: Update actions/setup-python action to v7
  ([#241](https://github.com/bartekmp/osmosmjerka/pull/241),
  [`b5089a6`](https://github.com/bartekmp/osmosmjerka/commit/b5089a68a592b039a1be9031baeab6429b87ff44))


## v1.51.1 (2026-08-01)

### Bug Fixes

- **deps**: Update dependency reportlab to v5
  ([#240](https://github.com/bartekmp/osmosmjerka/pull/240),
  [`a3c8c5f`](https://github.com/bartekmp/osmosmjerka/commit/a3c8c5f6678e91c179bcd5770c23e8f9d692266d))


## v1.51.0 (2026-07-29)

### Bug Fixes

- Key per-user cached responses by user, closing a cross-user leak
  ([#235](https://github.com/bartekmp/osmosmjerka/pull/235),
  [`b2eed9e`](https://github.com/bartekmp/osmosmjerka/commit/b2eed9e6cbc0232e489b82758b7254aef6661ba5))

- Schedule the expired-notification and expired-set purges
  ([#235](https://github.com/bartekmp/osmosmjerka/pull/235),
  [`b2eed9e`](https://github.com/bartekmp/osmosmjerka/commit/b2eed9e6cbc0232e489b82758b7254aef6661ba5))

### Chores

- Delete dead code and unused translation keys
  ([#235](https://github.com/bartekmp/osmosmjerka/pull/235),
  [`b2eed9e`](https://github.com/bartekmp/osmosmjerka/commit/b2eed9e6cbc0232e489b82758b7254aef6661ba5))

- Modernise type annotations and enable ruff UP
  ([#235](https://github.com/bartekmp/osmosmjerka/pull/235),
  [`b2eed9e`](https://github.com/bartekmp/osmosmjerka/commit/b2eed9e6cbc0232e489b82758b7254aef6661ba5))

- Remove i18n keys unreachable by dynamic lookup
  ([#235](https://github.com/bartekmp/osmosmjerka/pull/235),
  [`b2eed9e`](https://github.com/bartekmp/osmosmjerka/commit/b2eed9e6cbc0232e489b82758b7254aef6661ba5))

### Features

- Add shared authed API client ([#235](https://github.com/bartekmp/osmosmjerka/pull/235),
  [`b2eed9e`](https://github.com/bartekmp/osmosmjerka/commit/b2eed9e6cbc0232e489b82758b7254aef6661ba5))

### Refactoring

- Drop the token props left dead by the API client migration
  ([#235](https://github.com/bartekmp/osmosmjerka/pull/235),
  [`b2eed9e`](https://github.com/bartekmp/osmosmjerka/commit/b2eed9e6cbc0232e489b82758b7254aef6661ba5))

- Extract the shared phrase-set form state into a hook
  ([#235](https://github.com/bartekmp/osmosmjerka/pull/235),
  [`b2eed9e`](https://github.com/bartekmp/osmosmjerka/commit/b2eed9e6cbc0232e489b82758b7254aef6661ba5))

- Move the admin/teacher API hooks onto the shared client
  ([#235](https://github.com/bartekmp/osmosmjerka/pull/235),
  [`b2eed9e`](https://github.com/bartekmp/osmosmjerka/commit/b2eed9e6cbc0232e489b82758b7254aef6661ba5))

- Move the axios-based leaf components onto the shared client
  ([#235](https://github.com/bartekmp/osmosmjerka/pull/235),
  [`b2eed9e`](https://github.com/bartekmp/osmosmjerka/commit/b2eed9e6cbc0232e489b82758b7254aef6661ba5))

- Move the game hooks onto the shared API client
  ([#235](https://github.com/bartekmp/osmosmjerka/pull/235),
  [`b2eed9e`](https://github.com/bartekmp/osmosmjerka/commit/b2eed9e6cbc0232e489b82758b7254aef6661ba5))

- Move useAdminApi onto the shared client ([#235](https://github.com/bartekmp/osmosmjerka/pull/235),
  [`b2eed9e`](https://github.com/bartekmp/osmosmjerka/commit/b2eed9e6cbc0232e489b82758b7254aef6661ba5))

- Remove dead code, consolidate duplication, fix a cross-user cache leak
  ([#235](https://github.com/bartekmp/osmosmjerka/pull/235),
  [`b2eed9e`](https://github.com/bartekmp/osmosmjerka/commit/b2eed9e6cbc0232e489b82758b7254aef6661ba5))

- Share JWT decode/resolve helpers, check SECRET_KEY at startup
  ([#235](https://github.com/bartekmp/osmosmjerka/pull/235),
  [`b2eed9e`](https://github.com/bartekmp/osmosmjerka/commit/b2eed9e6cbc0232e489b82758b7254aef6661ba5))

- Stop hand-building auth headers across the leaf components
  ([#235](https://github.com/bartekmp/osmosmjerka/pull/235),
  [`b2eed9e`](https://github.com/bartekmp/osmosmjerka/commit/b2eed9e6cbc0232e489b82758b7254aef6661ba5))


## v1.50.0 (2026-07-20)

### Features

- Embed Review Sprint in My Study, self-provision a staging demo account
  ([#234](https://github.com/bartekmp/osmosmjerka/pull/234),
  [`fb0ded8`](https://github.com/bartekmp/osmosmjerka/commit/fb0ded820ea9f99588b71a81034da65c1908dcfb))


## v1.49.1 (2026-07-20)

### Chores

- **deps**: Update actions/setup-node action to v7
  ([#232](https://github.com/bartekmp/osmosmjerka/pull/232),
  [`5b01f6a`](https://github.com/bartekmp/osmosmjerka/commit/5b01f6acbc3eee55df4a8817386c2a71f0e686a5))

### Documentation

- Update README and demo GIFs for mastery/streak progression
  ([#231](https://github.com/bartekmp/osmosmjerka/pull/231),
  [`899c217`](https://github.com/bartekmp/osmosmjerka/commit/899c217d24d23308460c5f551123285d2f18a30e))


## v1.49.0 (2026-07-17)

### Bug Fixes

- Wrap long test lines flagged by ruff E501
  ([#230](https://github.com/bartekmp/osmosmjerka/pull/230),
  [`d7c542f`](https://github.com/bartekmp/osmosmjerka/commit/d7c542f554aad55aa17252e6b75b200915c11366))

### Features

- Add crossword export (PNG/DOCX) ([#230](https://github.com/bartekmp/osmosmjerka/pull/230),
  [`d7c542f`](https://github.com/bartekmp/osmosmjerka/commit/d7c542f554aad55aa17252e6b75b200915c11366))

- Add crossword export (PNG/DOCX), matching word search
  ([#230](https://github.com/bartekmp/osmosmjerka/pull/230),
  [`d7c542f`](https://github.com/bartekmp/osmosmjerka/commit/d7c542f554aad55aa17252e6b75b200915c11366))


## v1.48.2 (2026-07-17)

### Bug Fixes

- Regenerate lockfile with npm 11 to fix npm ci in Docker/CI
  ([#229](https://github.com/bartekmp/osmosmjerka/pull/229),
  [`73603b2`](https://github.com/bartekmp/osmosmjerka/commit/73603b2a0be776131873187234cd43b8ee6259cc))

### Chores

- Track package-lock.json, switch installs to npm ci
  ([#229](https://github.com/bartekmp/osmosmjerka/pull/229),
  [`73603b2`](https://github.com/bartekmp/osmosmjerka/commit/73603b2a0be776131873187234cd43b8ee6259cc))


## v1.48.1 (2026-07-17)

### Bug Fixes

- Opt e2e smoke sessions out of Training so it stops eating clicks
  ([#228](https://github.com/bartekmp/osmosmjerka/pull/228),
  [`55bce31`](https://github.com/bartekmp/osmosmjerka/commit/55bce3156f9129de6254616d675e64a7087ec8d3))


## v1.48.0 (2026-07-16)

### Bug Fixes

- Cap phrase-list word width instead of unbounded growth
  ([#227](https://github.com/bartekmp/osmosmjerka/pull/227),
  [`6259c52`](https://github.com/bartekmp/osmosmjerka/commit/6259c52486bfbf5cc25202e933f1fc9b11f49a72))

- Pin overflow-x on the mobile phrase-list sheet too
  ([#227](https://github.com/bartekmp/osmosmjerka/pull/227),
  [`6259c52`](https://github.com/bartekmp/osmosmjerka/commit/6259c52486bfbf5cc25202e933f1fc9b11f49a72))

- Pin sidebar overflow-x explicitly, stopping its own scrollbar
  ([#227](https://github.com/bartekmp/osmosmjerka/pull/227),
  [`6259c52`](https://github.com/bartekmp/osmosmjerka/commit/6259c52486bfbf5cc25202e933f1fc9b11f49a72))

- Training opt-out toggle, sidebar alignment, and phrase-list overflow
  ([#227](https://github.com/bartekmp/osmosmjerka/pull/227),
  [`6259c52`](https://github.com/bartekmp/osmosmjerka/commit/6259c52486bfbf5cc25202e933f1fc9b11f49a72))

### Features

- Remove arcade scoring, mastery/streak becomes sole progression
  ([#227](https://github.com/bartekmp/osmosmjerka/pull/227),
  [`6259c52`](https://github.com/bartekmp/osmosmjerka/commit/6259c52486bfbf5cc25202e933f1fc9b11f49a72))


## v1.47.2 (2026-07-14)

### Bug Fixes

- Babel deps update, renovate grouping ([#226](https://github.com/bartekmp/osmosmjerka/pull/226),
  [`c19fb65`](https://github.com/bartekmp/osmosmjerka/commit/c19fb65173fc6ec14502b667f90929ccf6cca0cf))

- Babel update ([#226](https://github.com/bartekmp/osmosmjerka/pull/226),
  [`c19fb65`](https://github.com/bartekmp/osmosmjerka/commit/c19fb65173fc6ec14502b667f90929ccf6cca0cf))

### Chores

- **deps**: Update dependency @babel/core to v8
  ([#226](https://github.com/bartekmp/osmosmjerka/pull/226),
  [`c19fb65`](https://github.com/bartekmp/osmosmjerka/commit/c19fb65173fc6ec14502b667f90929ccf6cca0cf))


## v1.47.1 (2026-07-14)

### Chores

- **deps**: Update actions/setup-python digest to ece7cb0
  ([#224](https://github.com/bartekmp/osmosmjerka/pull/224),
  [`531d28e`](https://github.com/bartekmp/osmosmjerka/commit/531d28e0b8d79d918cfdbb4bc2f79a608b9804b0))

- **deps**: Update docker/build-push-action digest to 53b7df9
  ([#225](https://github.com/bartekmp/osmosmjerka/pull/225),
  [`0503c1b`](https://github.com/bartekmp/osmosmjerka/commit/0503c1b232b13dce019cbd5dc2ed8b96be147dac))


## v1.47.0 (2026-07-05)

### Features

- Warm up the TTS engine on play-button hover
  ([#222](https://github.com/bartekmp/osmosmjerka/pull/222),
  [`264485d`](https://github.com/bartekmp/osmosmjerka/commit/264485d3503491a26942fa4e873306b367b911e5))


## v1.46.0 (2026-07-05)

### Bug Fixes

- Export all phrases including ignored categories
  ([#223](https://github.com/bartekmp/osmosmjerka/pull/223),
  [`51ac5e9`](https://github.com/bartekmp/osmosmjerka/commit/51ac5e9de18cd47218b6e8f72c0b2391b6b3353f))

### Features

- 'Keep & edit' action for resolving duplicates
  ([#223](https://github.com/bartekmp/osmosmjerka/pull/223),
  [`51ac5e9`](https://github.com/bartekmp/osmosmjerka/commit/51ac5e9de18cd47218b6e8f72c0b2391b6b3353f))

- Keep & edit for duplicates + export all phrases (incl. ignored)
  ([#223](https://github.com/bartekmp/osmosmjerka/pull/223),
  [`51ac5e9`](https://github.com/bartekmp/osmosmjerka/commit/51ac5e9de18cd47218b6e8f72c0b2391b6b3353f))


## v1.45.2 (2026-07-04)

### Bug Fixes

- Always npm install in e2e runner (stale workspace missing new deps)
  ([#221](https://github.com/bartekmp/osmosmjerka/pull/221),
  [`0899620`](https://github.com/bartekmp/osmosmjerka/commit/08996207b05c2e7162bdc1175ad2b9e5e3f2a8fe))


## v1.45.1 (2026-07-04)

### Bug Fixes

- Make admin play button match the edit/delete buttons
  ([#219](https://github.com/bartekmp/osmosmjerka/pull/219),
  [`3dfa95c`](https://github.com/bartekmp/osmosmjerka/commit/3dfa95cc57fdbd9622fb746d51ee8c9627757e16))

- Self-host in-browser TTS runtime (onnx loader + piper phonemizer)
  ([#220](https://github.com/bartekmp/osmosmjerka/pull/220),
  [`64d0ab3`](https://github.com/bartekmp/osmosmjerka/commit/64d0ab3357c78ab8be28734ba7718f93a26242d7))


## v1.45.0 (2026-07-04)

### Features

- Add TTS play button to admin browse records
  ([#217](https://github.com/bartekmp/osmosmjerka/pull/217),
  [`60fe40b`](https://github.com/bartekmp/osmosmjerka/commit/60fe40b85108b684954fb60a07548c72aff8b39c))


## v1.44.3 (2026-07-04)

### Bug Fixes

- Use dynamic free ports in e2e runner to avoid clashes
  ([#218](https://github.com/bartekmp/osmosmjerka/pull/218),
  [`c55f86b`](https://github.com/bartekmp/osmosmjerka/commit/c55f86be6bae04eb187708e566a8f1ab1c355aa8))


## v1.44.2 (2026-07-04)

### Bug Fixes

- Add server-side defaults for columns with only ORM defaults
  ([#216](https://github.com/bartekmp/osmosmjerka/pull/216),
  [`81dae9f`](https://github.com/bartekmp/osmosmjerka/commit/81dae9fc7a6ad6c31562fa4b1b1e554ea5e3b4dd))

### Continuous Integration

- Add Playwright E2E smoke tests for both game modes
  ([#215](https://github.com/bartekmp/osmosmjerka/pull/215),
  [`11ebd1e`](https://github.com/bartekmp/osmosmjerka/commit/11ebd1ebe1d5a1b5994f7920dbbb320feb0d2ac4))


## v1.44.1 (2026-07-04)

### Bug Fixes

- Crossword state loss on navigation, mobile focus trap, and add forfeit
  ([#214](https://github.com/bartekmp/osmosmjerka/pull/214),
  [`9734180`](https://github.com/bartekmp/osmosmjerka/commit/9734180fa4cadcb1a996ab5d5cfbb3cbf0e892eb))

### Continuous Integration

- Add disposable per-branch preview environments (Docker + prod DB clone)
  ([#211](https://github.com/bartekmp/osmosmjerka/pull/211),
  [`7a0a54b`](https://github.com/bartekmp/osmosmjerka/commit/7a0a54bc73728549b3e6036636b42d1c0d5d137e))

- Make preview pipeline agent configurable via PREVIEW_AGENT env var
  ([#212](https://github.com/bartekmp/osmosmjerka/pull/212),
  [`d6382f5`](https://github.com/bartekmp/osmosmjerka/commit/d6382f5efc8634035d98fd6b45cb87ede07de2e1))

- Only clone/deploy staging on an actual release
  ([#213](https://github.com/bartekmp/osmosmjerka/pull/213),
  [`2e30c60`](https://github.com/bartekmp/osmosmjerka/commit/2e30c6027429a1089dfea08d0baf93ef331928f8))


## v1.44.0 (2026-07-03)

### Bug Fixes

- Only show the loading splash on the main game pages
  ([#210](https://github.com/bartekmp/osmosmjerka/pull/210),
  [`12e29db`](https://github.com/bartekmp/osmosmjerka/commit/12e29db448414acf6517a44a1e3b3b4c5cdde264))

### Feature

- Local TTS support ([#210](https://github.com/bartekmp/osmosmjerka/pull/210),
  [`12e29db`](https://github.com/bartekmp/osmosmjerka/commit/12e29db448414acf6517a44a1e3b3b4c5cdde264))

### Features

- Admin TTS switch + sidebar training controls + training translations peek
  ([#210](https://github.com/bartekmp/osmosmjerka/pull/210),
  [`12e29db`](https://github.com/bartekmp/osmosmjerka/commit/12e29db448414acf6517a44a1e3b3b4c5cdde264))

- In-browser neural TTS with downloadable voice packs (SRS phase 4.5)
  ([#210](https://github.com/bartekmp/osmosmjerka/pull/210),
  [`12e29db`](https://github.com/bartekmp/osmosmjerka/commit/12e29db448414acf6517a44a1e3b3b4c5cdde264))

- Polish the review page (app header, clearer logged-out state, no stuck splash)
  ([#210](https://github.com/bartekmp/osmosmjerka/pull/210),
  [`12e29db`](https://github.com/bartekmp/osmosmjerka/commit/12e29db448414acf6517a44a1e3b3b4c5cdde264))


## v1.43.0 (2026-07-03)

### Code Style

- Apply ruff format to word_mastery and test_streak
  ([#209](https://github.com/bartekmp/osmosmjerka/pull/209),
  [`a5c586d`](https://github.com/bartekmp/osmosmjerka/commit/a5c586d9d1bfff45c2d7fff193e6379fe196ea2f))

### Documentation

- Add crossword mode screenshots to README
  ([#208](https://github.com/bartekmp/osmosmjerka/pull/208),
  [`c693be1`](https://github.com/bartekmp/osmosmjerka/commit/c693be1f48a6ebe16886be5fdf80248bc3d14b79))

- Crosswords mode description ([#208](https://github.com/bartekmp/osmosmjerka/pull/208),
  [`c693be1`](https://github.com/bartekmp/osmosmjerka/commit/c693be1f48a6ebe16886be5fdf80248bc3d14b79))

- Document crossword mode and notifications in README
  ([#208](https://github.com/bartekmp/osmosmjerka/pull/208),
  [`c693be1`](https://github.com/bartekmp/osmosmjerka/commit/c693be1f48a6ebe16886be5fdf80248bc3d14b79))

- Fix README inaccuracies (import format, roles, duplicates, version)
  ([#208](https://github.com/bartekmp/osmosmjerka/pull/208),
  [`c693be1`](https://github.com/bartekmp/osmosmjerka/commit/c693be1f48a6ebe16886be5fdf80248bc3d14b79))

- Update React and FastAPI version badges ([#208](https://github.com/bartekmp/osmosmjerka/pull/208),
  [`c693be1`](https://github.com/bartekmp/osmosmjerka/commit/c693be1f48a6ebe16886be5fdf80248bc3d14b79))

### Features

- Add /api/learn SRS endpoints + mastery persistence (phase 1 backend)
  ([#209](https://github.com/bartekmp/osmosmjerka/pull/209),
  [`a5c586d`](https://github.com/bartekmp/osmosmjerka/commit/a5c586d9d1bfff45c2d7fff193e6379fe196ea2f))

- Add per-word mastery model + SM-2-lite scheduler (SRS phase 0)
  ([#209](https://github.com/bartekmp/osmosmjerka/pull/209),
  [`a5c586d`](https://github.com/bartekmp/osmosmjerka/commit/a5c586d9d1bfff45c2d7fff193e6379fe196ea2f))

- Add review sprint surface (SRS phase 2) ([#209](https://github.com/bartekmp/osmosmjerka/pull/209),
  [`a5c586d`](https://github.com/bartekmp/osmosmjerka/commit/a5c586d9d1bfff45c2d7fff193e6379fe196ea2f))

- Add Training mode with per-word confidence rating (phase 1 frontend)
  ([#209](https://github.com/bartekmp/osmosmjerka/pull/209),
  [`a5c586d`](https://github.com/bartekmp/osmosmjerka/commit/a5c586d9d1bfff45c2d7fff193e6379fe196ea2f))

- Client-side TTS with listen button (SRS phase 4)
  ([#209](https://github.com/bartekmp/osmosmjerka/pull/209),
  [`a5c586d`](https://github.com/bartekmp/osmosmjerka/commit/a5c586d9d1bfff45c2d7fff193e6379fe196ea2f))

- Forgiving daily streak + rename streak_bonus->completion_bonus (SRS phase 3)
  ([#209](https://github.com/bartekmp/osmosmjerka/pull/209),
  [`a5c586d`](https://github.com/bartekmp/osmosmjerka/commit/a5c586d9d1bfff45c2d7fff193e6379fe196ea2f))

- Spaced-repetition learning modes (per-word mastery, Training, Review, streak, TTS)
  ([#209](https://github.com/bartekmp/osmosmjerka/pull/209),
  [`a5c586d`](https://github.com/bartekmp/osmosmjerka/commit/a5c586d9d1bfff45c2d7fff193e6379fe196ea2f))

### Refactoring

- Drop OS Web Speech TTS button (keep target_lang groundwork)
  ([#209](https://github.com/bartekmp/osmosmjerka/pull/209),
  [`a5c586d`](https://github.com/bartekmp/osmosmjerka/commit/a5c586d9d1bfff45c2d7fff193e6379fe196ea2f))


## v1.42.7 (2026-07-02)

### Bug Fixes

- Show app version in footer on mobile ([#206](https://github.com/bartekmp/osmosmjerka/pull/206),
  [`a6d7d6e`](https://github.com/bartekmp/osmosmjerka/commit/a6d7d6eb9235abecf6eed03b274fe361d8b30130))


## v1.42.6 (2026-07-02)

### Refactoring

- Scoring cleanup — single source of truth + stop penalizing hints
  ([#205](https://github.com/bartekmp/osmosmjerka/pull/205),
  [`e514a7e`](https://github.com/bartekmp/osmosmjerka/commit/e514a7ed759106e4a12bd4bce88428ea894d28f0))


## v1.42.5 (2026-07-02)

### Refactoring

- Migrate JSON-in-Text columns to native JSONB
  ([#204](https://github.com/bartekmp/osmosmjerka/pull/204),
  [`f2eb101`](https://github.com/bartekmp/osmosmjerka/commit/f2eb101b9662217ff8cbf05899e949941daf4a3c))


## v1.42.4 (2026-07-02)

### Bug Fixes

- Rework create language set ignored-categories picker
  ([#203](https://github.com/bartekmp/osmosmjerka/pull/203),
  [`4da7cd1`](https://github.com/bartekmp/osmosmjerka/commit/4da7cd133833b019b25ef273b68c825cccf615ba))


## v1.42.3 (2026-07-02)

### Bug Fixes

- Add language set selector to Duplicate Management
  ([#202](https://github.com/bartekmp/osmosmjerka/pull/202),
  [`54ad443`](https://github.com/bartekmp/osmosmjerka/commit/54ad44352616297a105aa1ea871a1e7c270590a1))

- Add missing i18n keys for System Settings buttons and profile description
  ([#202](https://github.com/bartekmp/osmosmjerka/pull/202),
  [`54ad443`](https://github.com/bartekmp/osmosmjerka/commit/54ad44352616297a105aa1ea871a1e7c270590a1))


## v1.42.2 (2026-07-01)

### Chores

- Drop legacy per-language-set phrase tables
  ([#201](https://github.com/bartekmp/osmosmjerka/pull/201),
  [`67c9b9d`](https://github.com/bartekmp/osmosmjerka/commit/67c9b9d0aff16fa7b894cafb2b7abf576569a24f))


## v1.42.1 (2026-07-01)

### Refactoring

- Consolidate per-language-set phrase tables into one table
  ([#200](https://github.com/bartekmp/osmosmjerka/pull/200),
  [`2ca7de9`](https://github.com/bartekmp/osmosmjerka/commit/2ca7de948566220e243ac4d01b8bbfd4e4ee0505))


## v1.42.0 (2026-06-30)

### Bug Fixes

- Stop the phrase-list blur being clipped at the sidebar edge
  ([#197](https://github.com/bartekmp/osmosmjerka/pull/197),
  [`ac7648b`](https://github.com/bartekmp/osmosmjerka/commit/ac7648b1a996b2bd462a6968cfcf1cf529c58b5f))

### Chores

- Ignore build/dist/coverage in eslint config
  ([#197](https://github.com/bartekmp/osmosmjerka/pull/197),
  [`ac7648b`](https://github.com/bartekmp/osmosmjerka/commit/ac7648b1a996b2bd462a6968cfcf1cf529c58b5f))

### Feature

- Overhaul layout structure ([#197](https://github.com/bartekmp/osmosmjerka/pull/197),
  [`ac7648b`](https://github.com/bartekmp/osmosmjerka/commit/ac7648b1a996b2bd462a6968cfcf1cf529c58b5f))

### Features

- Center logo and title on desktop ([#197](https://github.com/bartekmp/osmosmjerka/pull/197),
  [`ac7648b`](https://github.com/bartekmp/osmosmjerka/commit/ac7648b1a996b2bd462a6968cfcf1cf529c58b5f))

- Drive main layout by viewport width instead of pointer type
  ([#197](https://github.com/bartekmp/osmosmjerka/pull/197),
  [`ac7648b`](https://github.com/bartekmp/osmosmjerka/commit/ac7648b1a996b2bd462a6968cfcf1cf529c58b5f))

- Group logo with title, show logo-only on small screens
  ([#197](https://github.com/bartekmp/osmosmjerka/pull/197),
  [`ac7648b`](https://github.com/bartekmp/osmosmjerka/commit/ac7648b1a996b2bd462a6968cfcf1cf529c58b5f))

- Label the game-mode selector and match header button sizing
  ([#197](https://github.com/bartekmp/osmosmjerka/pull/197),
  [`ac7648b`](https://github.com/bartekmp/osmosmjerka/commit/ac7648b1a996b2bd462a6968cfcf1cf529c58b5f))

- Make sidebar compact density reactive to viewport
  ([#197](https://github.com/bartekmp/osmosmjerka/pull/197),
  [`ac7648b`](https://github.com/bartekmp/osmosmjerka/commit/ac7648b1a996b2bd462a6968cfcf1cf529c58b5f))

- Raise header touch targets to 44px minimum
  ([#197](https://github.com/bartekmp/osmosmjerka/pull/197),
  [`ac7648b`](https://github.com/bartekmp/osmosmjerka/commit/ac7648b1a996b2bd462a6968cfcf1cf529c58b5f))

- Rebuild header as a 3-region flexbox ([#197](https://github.com/bartekmp/osmosmjerka/pull/197),
  [`ac7648b`](https://github.com/bartekmp/osmosmjerka/commit/ac7648b1a996b2bd462a6968cfcf1cf529c58b5f))

- Remove cookie consent banner ([#197](https://github.com/bartekmp/osmosmjerka/pull/197),
  [`ac7648b`](https://github.com/bartekmp/osmosmjerka/commit/ac7648b1a996b2bd462a6968cfcf1cf529c58b5f))

- Unify control action button sizing into one class
  ([#197](https://github.com/bartekmp/osmosmjerka/pull/197),
  [`ac7648b`](https://github.com/bartekmp/osmosmjerka/commit/ac7648b1a996b2bd462a6968cfcf1cf529c58b5f))

### Refactoring

- Dedupe PhraseList activation into a single handler
  ([#197](https://github.com/bartekmp/osmosmjerka/pull/197),
  [`ac7648b`](https://github.com/bartekmp/osmosmjerka/commit/ac7648b1a996b2bd462a6968cfcf1cf529c58b5f))

- Replace all remaining emoji with MUI icons
  ([#197](https://github.com/bartekmp/osmosmjerka/pull/197),
  [`ac7648b`](https://github.com/bartekmp/osmosmjerka/commit/ac7648b1a996b2bd462a6968cfcf1cf529c58b5f))

- Replace emoji action icons with MUI icons
  ([#197](https://github.com/bartekmp/osmosmjerka/pull/197),
  [`ac7648b`](https://github.com/bartekmp/osmosmjerka/commit/ac7648b1a996b2bd462a6968cfcf1cf529c58b5f))

- Route console calls through a dev-only logger
  ([#197](https://github.com/bartekmp/osmosmjerka/pull/197),
  [`ac7648b`](https://github.com/bartekmp/osmosmjerka/commit/ac7648b1a996b2bd462a6968cfcf1cf529c58b5f))

- Single-source the scrabble theme colors ([#197](https://github.com/bartekmp/osmosmjerka/pull/197),
  [`ac7648b`](https://github.com/bartekmp/osmosmjerka/commit/ac7648b1a996b2bd462a6968cfcf1cf529c58b5f))

- Use stable keys instead of array index in lists
  ([#197](https://github.com/bartekmp/osmosmjerka/pull/197),
  [`ac7648b`](https://github.com/bartekmp/osmosmjerka/commit/ac7648b1a996b2bd462a6968cfcf1cf529c58b5f))

- Use useMediaQuery for layout instead of manual resize listeners
  ([#197](https://github.com/bartekmp/osmosmjerka/pull/197),
  [`ac7648b`](https://github.com/bartekmp/osmosmjerka/commit/ac7648b1a996b2bd462a6968cfcf1cf529c58b5f))


## v1.41.24 (2026-06-30)

### Refactoring

- Add Pydantic models for private list request bodies
  ([#196](https://github.com/bartekmp/osmosmjerka/pull/196),
  [`6d0ea6d`](https://github.com/bartekmp/osmosmjerka/commit/6d0ea6d87ff85f7539cacd7231b6f391f75d2e70))

- Backed code quality ([#196](https://github.com/bartekmp/osmosmjerka/pull/196),
  [`6d0ea6d`](https://github.com/bartekmp/osmosmjerka/commit/6d0ea6d87ff85f7539cacd7231b6f391f75d2e70))

- Split teacher_sets.py into CRUD, access, and session modules
  ([#196](https://github.com/bartekmp/osmosmjerka/pull/196),
  [`6d0ea6d`](https://github.com/bartekmp/osmosmjerka/commit/6d0ea6d87ff85f7539cacd7231b6f391f75d2e70))

- Stop silently swallowing exceptions in API handlers
  ([#196](https://github.com/bartekmp/osmosmjerka/pull/196),
  [`6d0ea6d`](https://github.com/bartekmp/osmosmjerka/commit/6d0ea6d87ff85f7539cacd7231b6f391f75d2e70))


## v1.41.23 (2026-06-29)

### Bug Fixes

- Use withCredentials+GIT_SSH_COMMAND instead of sshagent (plugin not installed)
  ([`bab23b8`](https://github.com/bartekmp/osmosmjerka/commit/bab23b8c04dbc3245a5af9aa78a53f2c8127243d))


## v1.41.22 (2026-06-29)

### Bug Fixes

- Wrap gitops git operations in sshagent for deploy key auth
  ([`c6f416c`](https://github.com/bartekmp/osmosmjerka/commit/c6f416c5a6730180ad76e371567d0e9a7b9aa0eb))


## v1.41.21 (2026-06-28)

### Bug Fixes

- Silence noisy test output across frontend and backend
  ([#195](https://github.com/bartekmp/osmosmjerka/pull/195),
  [`dd4c1dd`](https://github.com/bartekmp/osmosmjerka/commit/dd4c1dd3dccd4e696943be9b916a5ddb48de0930))

### Chores

- Migrate from httpx to httpx2 for starlette compatibility
  ([#195](https://github.com/bartekmp/osmosmjerka/pull/195),
  [`dd4c1dd`](https://github.com/bartekmp/osmosmjerka/commit/dd4c1dd3dccd4e696943be9b916a5ddb48de0930))


## v1.41.20 (2026-06-28)

### Bug Fixes

- Add Alembic for schema migrations ([#194](https://github.com/bartekmp/osmosmjerka/pull/194),
  [`9b59aab`](https://github.com/bartekmp/osmosmjerka/commit/9b59aabebf386c591d2f384912059b0018ec8d15))

- Alembic DB migrations ([#194](https://github.com/bartekmp/osmosmjerka/pull/194),
  [`9b59aab`](https://github.com/bartekmp/osmosmjerka/commit/9b59aabebf386c591d2f384912059b0018ec8d15))

- Alembic runs cleanly on startup without blocking event loop
  ([#194](https://github.com/bartekmp/osmosmjerka/pull/194),
  [`9b59aab`](https://github.com/bartekmp/osmosmjerka/commit/9b59aabebf386c591d2f384912059b0018ec8d15))

### Chores

- Strip alembic boilerplate comments and README
  ([#194](https://github.com/bartekmp/osmosmjerka/pull/194),
  [`9b59aab`](https://github.com/bartekmp/osmosmjerka/commit/9b59aabebf386c591d2f384912059b0018ec8d15))

### Continuous Integration

- Fix wrong variable expansion
  ([`8b9c9bd`](https://github.com/bartekmp/osmosmjerka/commit/8b9c9bd502291ace66a58d043bb2faf8521c1bed))

- Use the same linters and formatters as in GHA
  ([#193](https://github.com/bartekmp/osmosmjerka/pull/193),
  [`c6d09ca`](https://github.com/bartekmp/osmosmjerka/commit/c6d09cae433c4b8020ac986570515392c59c9ed9))


## v1.41.19 (2026-06-27)

### Chores

- **deps**: Update actions/create-github-app-token digest to bcd2ba4
  ([#188](https://github.com/bartekmp/osmosmjerka/pull/188),
  [`3b3b294`](https://github.com/bartekmp/osmosmjerka/commit/3b3b2949e491acf485672459f5e1cf506e14c00d))


## v1.41.18 (2026-06-27)

### Chores

- **deps**: Update actions/checkout action to v7
  ([#191](https://github.com/bartekmp/osmosmjerka/pull/191),
  [`92987c4`](https://github.com/bartekmp/osmosmjerka/commit/92987c4cad8f79973e33ef92c280c668289e1ddb))

- **deps**: Update docker/build-push-action digest to f9f3042
  ([#189](https://github.com/bartekmp/osmosmjerka/pull/189),
  [`3852017`](https://github.com/bartekmp/osmosmjerka/commit/385201770b92c85a9eee5598b7f4dc804d7a4a46))

- **deps**: Update docker/login-action digest to 650006c
  ([#190](https://github.com/bartekmp/osmosmjerka/pull/190),
  [`2c32261`](https://github.com/bartekmp/osmosmjerka/commit/2c322618f93017e9b1571d56606d8e1ece0bf81e))


## v1.41.17 (2026-06-27)

### Bug Fixes

- UseCategories re-fetching on every category selection
  ([#192](https://github.com/bartekmp/osmosmjerka/pull/192),
  [`b4e0eb2`](https://github.com/bartekmp/osmosmjerka/commit/b4e0eb21d07ff119a9d33f719f6d40216f7bee71))

### Refactoring

- App decomposition ([#192](https://github.com/bartekmp/osmosmjerka/pull/192),
  [`b4e0eb2`](https://github.com/bartekmp/osmosmjerka/commit/b4e0eb21d07ff119a9d33f719f6d40216f7bee71))

- Extract auth, session, scoring, preferences, whats-new hooks from App.jsx
  ([#192](https://github.com/bartekmp/osmosmjerka/pull/192),
  [`b4e0eb2`](https://github.com/bartekmp/osmosmjerka/commit/b4e0eb21d07ff119a9d33f719f6d40216f7bee71))

- Extract categories and splash hooks from App.jsx
  ([#192](https://github.com/bartekmp/osmosmjerka/pull/192),
  [`b4e0eb2`](https://github.com/bartekmp/osmosmjerka/commit/b4e0eb21d07ff119a9d33f719f6d40216f7bee71))

- Extract GameView component from App.jsx ([#192](https://github.com/bartekmp/osmosmjerka/pull/192),
  [`b4e0eb2`](https://github.com/bartekmp/osmosmjerka/commit/b4e0eb21d07ff119a9d33f719f6d40216f7bee71))


## v1.41.16 (2026-06-13)

### Chores

- Pin Node/Python to shipped versions in CI and serialize release job
  ([#186](https://github.com/bartekmp/osmosmjerka/pull/186),
  [`957ec1c`](https://github.com/bartekmp/osmosmjerka/commit/957ec1cf57a8d5e0fc8d9c505e29cce7b337983d))


## v1.41.15 (2026-06-13)

### Bug Fixes

- Migrate Box/Grid/Typography system props to sx for MUI v9
  ([#185](https://github.com/bartekmp/osmosmjerka/pull/185),
  [`a7920d2`](https://github.com/bartekmp/osmosmjerka/commit/a7920d2b9dd049a9469a5d5560bbc12ce64d57b2))

- Migrate removed MUI v9 overlay slot props to slots/slotProps
  ([#185](https://github.com/bartekmp/osmosmjerka/pull/185),
  [`a7920d2`](https://github.com/bartekmp/osmosmjerka/commit/a7920d2b9dd049a9469a5d5560bbc12ce64d57b2))

- Migrate Typography display prop to sx in NotificationList
  ([#185](https://github.com/bartekmp/osmosmjerka/pull/185),
  [`a7920d2`](https://github.com/bartekmp/osmosmjerka/commit/a7920d2b9dd049a9469a5d5560bbc12ce64d57b2))

- Mui v9 compatibility issues ([#185](https://github.com/bartekmp/osmosmjerka/pull/185),
  [`a7920d2`](https://github.com/bartekmp/osmosmjerka/commit/a7920d2b9dd049a9469a5d5560bbc12ce64d57b2))

- Stop root-admin hash check warning on every startup
  ([#184](https://github.com/bartekmp/osmosmjerka/pull/184),
  [`57f2c15`](https://github.com/bartekmp/osmosmjerka/commit/57f2c15990fc3fc2e0cf02a316712166e2bb475a))

### Chores

- Guard MUI v9 system-prop regressions and remove dead StyledComponents
  ([#185](https://github.com/bartekmp/osmosmjerka/pull/185),
  [`a7920d2`](https://github.com/bartekmp/osmosmjerka/commit/a7920d2b9dd049a9469a5d5560bbc12ce64d57b2))


## v1.41.14 (2026-06-12)

### Bug Fixes

- Detect touch via any-pointer:coarse to avoid Firefox/Wayland false positive
  ([#183](https://github.com/bartekmp/osmosmjerka/pull/183),
  [`9528705`](https://github.com/bartekmp/osmosmjerka/commit/9528705b47bb3398e10343513dca4789efb14765))

- Gate mobile score bar, FABs and padding on useMobileLayout not raw touch
  ([#183](https://github.com/bartekmp/osmosmjerka/pull/183),
  [`9528705`](https://github.com/bartekmp/osmosmjerka/commit/9528705b47bb3398e10343513dca4789efb14765))

- Migrate remaining admin Stack alignItems/justifyContent/flexWrap to sx for MUI v9
  ([#183](https://github.com/bartekmp/osmosmjerka/pull/183),
  [`9528705`](https://github.com/bartekmp/osmosmjerka/commit/9528705b47bb3398e10343513dca4789efb14765))

- Move Stack alignItems/justifyContent into sx (removed as props in MUI v9)
  ([#183](https://github.com/bartekmp/osmosmjerka/pull/183),
  [`9528705`](https://github.com/bartekmp/osmosmjerka/commit/9528705b47bb3398e10343513dca4789efb14765))

- Touch wide duplicate layout, layout rendering problems
  ([#183](https://github.com/bartekmp/osmosmjerka/pull/183),
  [`9528705`](https://github.com/bartekmp/osmosmjerka/commit/9528705b47bb3398e10343513dca4789efb14765))


## v1.41.13 (2026-06-12)

### Chores

- **deps**: Upgrade MUI to v9, vite to v8, plugin-react to v6, Node to 22
  ([#182](https://github.com/bartekmp/osmosmjerka/pull/182),
  [`ab1338a`](https://github.com/bartekmp/osmosmjerka/commit/ab1338a085d806e77e5b1d5494c58e1640956279))


## v1.41.12 (2026-04-28)

### Chores

- **deps**: Update actions/setup-node digest to 48b55a0
  ([#177](https://github.com/bartekmp/osmosmjerka/pull/177),
  [`0b73bd3`](https://github.com/bartekmp/osmosmjerka/commit/0b73bd334cbedf51b50167767e4fefbebb5d12eb))

- **deps**: Update postgres:18 docker digest to 7848165
  ([#178](https://github.com/bartekmp/osmosmjerka/pull/178),
  [`24c615e`](https://github.com/bartekmp/osmosmjerka/commit/24c615ebde514898f0652d7ad46ece77e1ba8988))


## v1.41.11 (2026-04-20)

### Chores

- **deps**: Update postgres:18 docker digest to 52e6ffd
  ([#176](https://github.com/bartekmp/osmosmjerka/pull/176),
  [`f968170`](https://github.com/bartekmp/osmosmjerka/commit/f968170bbe883bc16422223e212e1a0fd9fb0911))


## v1.41.10 (2026-04-14)

### Chores

- **deps**: Update actions/create-github-app-token digest to 1b10c78
  ([#174](https://github.com/bartekmp/osmosmjerka/pull/174),
  [`938214a`](https://github.com/bartekmp/osmosmjerka/commit/938214a7382c62381d1882408622ff3085a73658))

- **deps**: Update docker/build-push-action digest to bcafcac
  ([#175](https://github.com/bartekmp/osmosmjerka/pull/175),
  [`7cbfdda`](https://github.com/bartekmp/osmosmjerka/commit/7cbfdda9b338908ec8c76fd18324150fb38124fc))


## v1.41.9 (2026-04-06)

### Chores

- **deps**: Update docker/login-action digest to 4907a6d
  ([#173](https://github.com/bartekmp/osmosmjerka/pull/173),
  [`032a324`](https://github.com/bartekmp/osmosmjerka/commit/032a3248eab7c7523957ac4c2e41c9abd07699dc))


## v1.41.8 (2026-04-04)

### Chores

- **deps**: Update postgres:18 docker digest to a9abf42
  ([#171](https://github.com/bartekmp/osmosmjerka/pull/171),
  [`f1d5c5a`](https://github.com/bartekmp/osmosmjerka/commit/f1d5c5a8d3b08b6f4e51e8c4db25c030e6b0bd53))


## v1.41.7 (2026-04-04)

### Chores

- **deps**: Update actions/setup-node digest to 53b8394
  ([#170](https://github.com/bartekmp/osmosmjerka/pull/170),
  [`85b966f`](https://github.com/bartekmp/osmosmjerka/commit/85b966f87ea2eff32456a0ca523fad1106fcf287))


## v1.41.6 (2026-04-01)

### Bug Fixes

- **deps**: Update python dependencies ([#172](https://github.com/bartekmp/osmosmjerka/pull/172),
  [`8c15450`](https://github.com/bartekmp/osmosmjerka/commit/8c154501ce67e6190941af77faeaa2bd67465257))


## v1.41.5 (2026-03-17)

### Chores

- **deps**: Update actions/create-github-app-token action to v3
  ([#168](https://github.com/bartekmp/osmosmjerka/pull/168),
  [`f15b944`](https://github.com/bartekmp/osmosmjerka/commit/f15b944e4e55d85d36558aa480ab33482273e367))

- **deps**: Update docker/setup-buildx-action action to v4
  ([#169](https://github.com/bartekmp/osmosmjerka/pull/169),
  [`a384f50`](https://github.com/bartekmp/osmosmjerka/commit/a384f50659c41c565a68c5281df7fd0e901e26ca))


## v1.41.4 (2026-03-10)

### Chores

- **deps**: Update docker/build-push-action action to v7
  ([#166](https://github.com/bartekmp/osmosmjerka/pull/166),
  [`efb8939`](https://github.com/bartekmp/osmosmjerka/commit/efb8939e7d20a2e387501c97dc27bf217995f2ed))

- **deps**: Update docker/login-action action to v4
  ([#167](https://github.com/bartekmp/osmosmjerka/pull/167),
  [`5aa1e1d`](https://github.com/bartekmp/osmosmjerka/commit/5aa1e1d9a5bf9076c67c520c8dfd3947a4b7006b))


## v1.41.3 (2026-03-02)

### Bug Fixes

- Code formatting ([#165](https://github.com/bartekmp/osmosmjerka/pull/165),
  [`1d79b16`](https://github.com/bartekmp/osmosmjerka/commit/1d79b16928763728ae7eee7cafcf31540d355ea8))

- Loading phrases in record browser ([#164](https://github.com/bartekmp/osmosmjerka/pull/164),
  [`cbf83e5`](https://github.com/bartekmp/osmosmjerka/commit/cbf83e52d3eb9437036d988784b085b44f7ee7e8))

### Chores

- Update python deps
  ([`70574e8`](https://github.com/bartekmp/osmosmjerka/commit/70574e8a048b7b8beed6bd4e2721c58b461e58d1))

### Refactoring

- Extract AddCustomPhraseDialog from PrivateListManager
  ([#164](https://github.com/bartekmp/osmosmjerka/pull/164),
  [`cbf83e5`](https://github.com/bartekmp/osmosmjerka/commit/cbf83e52d3eb9437036d988784b085b44f7ee7e8))

- Extract BatchImportDialog from PrivateListManager
  ([#164](https://github.com/bartekmp/osmosmjerka/pull/164),
  [`cbf83e5`](https://github.com/bartekmp/osmosmjerka/commit/cbf83e52d3eb9437036d988784b085b44f7ee7e8))

- Extract CreateListDialog from PrivateListManager
  ([#164](https://github.com/bartekmp/osmosmjerka/pull/164),
  [`cbf83e5`](https://github.com/bartekmp/osmosmjerka/commit/cbf83e52d3eb9437036d988784b085b44f7ee7e8))

- Extract DeleteConfirmationDialog from PrivateListManager
  ([#164](https://github.com/bartekmp/osmosmjerka/pull/164),
  [`cbf83e5`](https://github.com/bartekmp/osmosmjerka/commit/cbf83e52d3eb9437036d988784b085b44f7ee7e8))

- Extract scoring utilities from App.jsx ([#164](https://github.com/bartekmp/osmosmjerka/pull/164),
  [`cbf83e5`](https://github.com/bartekmp/osmosmjerka/commit/cbf83e52d3eb9437036d988784b085b44f7ee7e8))

- Extract ShareListDialog from PrivateListManager
  ([#164](https://github.com/bartekmp/osmosmjerka/pull/164),
  [`cbf83e5`](https://github.com/bartekmp/osmosmjerka/commit/cbf83e52d3eb9437036d988784b085b44f7ee7e8))

- Extract StatisticsDashboard tabs and colocate BrowseRecords components
  ([#164](https://github.com/bartekmp/osmosmjerka/pull/164),
  [`cbf83e5`](https://github.com/bartekmp/osmosmjerka/commit/cbf83e52d3eb9437036d988784b085b44f7ee7e8))

- Extract StatisticsDialog from PrivateListManager
  ([#164](https://github.com/bartekmp/osmosmjerka/pull/164),
  [`cbf83e5`](https://github.com/bartekmp/osmosmjerka/commit/cbf83e52d3eb9437036d988784b085b44f7ee7e8))

- Fix backend scripts formatting ([#164](https://github.com/bartekmp/osmosmjerka/pull/164),
  [`cbf83e5`](https://github.com/bartekmp/osmosmjerka/commit/cbf83e52d3eb9437036d988784b085b44f7ee7e8))

- Fix tests formatting ([#164](https://github.com/bartekmp/osmosmjerka/pull/164),
  [`cbf83e5`](https://github.com/bartekmp/osmosmjerka/commit/cbf83e52d3eb9437036d988784b085b44f7ee7e8))

- Replace boolean view state with single activeView string
  ([#164](https://github.com/bartekmp/osmosmjerka/pull/164),
  [`cbf83e5`](https://github.com/bartekmp/osmosmjerka/commit/cbf83e52d3eb9437036d988784b085b44f7ee7e8))

- Split components & add tests ([#164](https://github.com/bartekmp/osmosmjerka/pull/164),
  [`cbf83e5`](https://github.com/bartekmp/osmosmjerka/commit/cbf83e52d3eb9437036d988784b085b44f7ee7e8))

### Testing

- Add comprehensive tests for GameHeader and Timer components
  ([#164](https://github.com/bartekmp/osmosmjerka/pull/164),
  [`cbf83e5`](https://github.com/bartekmp/osmosmjerka/commit/cbf83e52d3eb9437036d988784b085b44f7ee7e8))

- Add comprehensive tests for ScoreDisplay component
  ([#164](https://github.com/bartekmp/osmosmjerka/pull/164),
  [`cbf83e5`](https://github.com/bartekmp/osmosmjerka/commit/cbf83e52d3eb9437036d988784b085b44f7ee7e8))

- Add tests for CreateListDialog and DeleteConfirmationDialog
  ([#164](https://github.com/bartekmp/osmosmjerka/pull/164),
  [`cbf83e5`](https://github.com/bartekmp/osmosmjerka/commit/cbf83e52d3eb9437036d988784b085b44f7ee7e8))

- Add tests for remaining dialog components
  ([#164](https://github.com/bartekmp/osmosmjerka/pull/164),
  [`cbf83e5`](https://github.com/bartekmp/osmosmjerka/commit/cbf83e52d3eb9437036d988784b085b44f7ee7e8))


## v1.41.2 (2026-03-01)

### Chores

- **deps**: Update docker/login-action digest to c94ce9f
  ([#161](https://github.com/bartekmp/osmosmjerka/pull/161),
  [`315bbd4`](https://github.com/bartekmp/osmosmjerka/commit/315bbd4b334dacb1722a03e310824f588753ddeb))

- **deps**: Update postgres:18 docker digest to 69e8582
  ([#162](https://github.com/bartekmp/osmosmjerka/pull/162),
  [`d1e538c`](https://github.com/bartekmp/osmosmjerka/commit/d1e538c856f46cb8a77b97bda01d8c89a8062f3a))


## v1.41.1 (2026-03-01)

### Chores

- **deps**: Pin dependencies ([#156](https://github.com/bartekmp/osmosmjerka/pull/156),
  [`2267c9e`](https://github.com/bartekmp/osmosmjerka/commit/2267c9e8e69a316d60f38a1f7f2982776b6da8b9))

- **deps**: Update actions/checkout digest to de0fac2
  ([#157](https://github.com/bartekmp/osmosmjerka/pull/157),
  [`ceb46e0`](https://github.com/bartekmp/osmosmjerka/commit/ceb46e03c3024a28ed29d071aa577d3b0a5bb744))

- **deps**: Update actions/setup-node digest to 6044e13
  ([#158](https://github.com/bartekmp/osmosmjerka/pull/158),
  [`75ff55e`](https://github.com/bartekmp/osmosmjerka/commit/75ff55ee8bf02bb839231d666842a5763d9a6e90))

- **deps**: Update actions/setup-python digest to a309ff8
  ([#159](https://github.com/bartekmp/osmosmjerka/pull/159),
  [`1d7f670`](https://github.com/bartekmp/osmosmjerka/commit/1d7f670883f8f6a55876c3ae56c9ab5ead57569b))

- **deps**: Update docker/build-push-action digest to 10e90e3
  ([#160](https://github.com/bartekmp/osmosmjerka/pull/160),
  [`56dc889`](https://github.com/bartekmp/osmosmjerka/commit/56dc8898edfbd6799ba989c8c04b9a9c0989d205))


## v1.41.0 (2026-02-12)

### Features

- Improve crossword UX with auto-focus and simplified difficulty labels
  ([#153](https://github.com/bartekmp/osmosmjerka/pull/153),
  [`c83ef95`](https://github.com/bartekmp/osmosmjerka/commit/c83ef95b5a29df124018ee6fce29156a822f7b92))


## v1.40.1 (2026-01-29)

### Bug Fixes

- Resolve App.test.jsx failures by updating mock data and expectations
  ([#152](https://github.com/bartekmp/osmosmjerka/pull/152),
  [`5221ef1`](https://github.com/bartekmp/osmosmjerka/commit/5221ef15233450498775a98dff5ffe56e2773a05))

- Resolve grid layout shifts, ghost phrases, and improve loading UI
  ([#152](https://github.com/bartekmp/osmosmjerka/pull/152),
  [`5221ef1`](https://github.com/bartekmp/osmosmjerka/commit/5221ef15233450498775a98dff5ffe56e2773a05))


## v1.40.0 (2026-01-28)

### Bug Fixes

- Add keyboard accessibility to crossword clue items
  ([#151](https://github.com/bartekmp/osmosmjerka/pull/151),
  [`b5d015c`](https://github.com/bartekmp/osmosmjerka/commit/b5d015cfc4149a2412447d994fe4d930108c3a45))

- Integration fixes for crossword mode ([#151](https://github.com/bartekmp/osmosmjerka/pull/151),
  [`b5d015c`](https://github.com/bartekmp/osmosmjerka/commit/b5d015cfc4149a2412447d994fe4d930108c3a45))

- Lint backend code ([#151](https://github.com/bartekmp/osmosmjerka/pull/151),
  [`b5d015c`](https://github.com/bartekmp/osmosmjerka/commit/b5d015cfc4149a2412447d994fe4d930108c3a45))

- Phase 4.5 crossword bug fixes ([#151](https://github.com/bartekmp/osmosmjerka/pull/151),
  [`b5d015c`](https://github.com/bartekmp/osmosmjerka/commit/b5d015cfc4149a2412447d994fe4d930108c3a45))

- Resolve hint translation lookup issue by using 'crossword.' prefix
  ([#151](https://github.com/bartekmp/osmosmjerka/pull/151),
  [`b5d015c`](https://github.com/bartekmp/osmosmjerka/commit/b5d015cfc4149a2412447d994fe4d930108c3a45))

- Resolve ReferenceError in CrosswordGrid (isActive usage)
  ([#151](https://github.com/bartekmp/osmosmjerka/pull/151),
  [`b5d015c`](https://github.com/bartekmp/osmosmjerka/commit/b5d015cfc4149a2412447d994fe4d930108c3a45))

- Resolve syntax errors and duplicate props in MobilePhraseListSheet and add Crossword refinements
  ([#151](https://github.com/bartekmp/osmosmjerka/pull/151),
  [`b5d015c`](https://github.com/bartekmp/osmosmjerka/commit/b5d015cfc4149a2412447d994fe4d930108c3a45))

- Resolve SyntaxError in appHelpers.js (duplicate property)
  ([#151](https://github.com/bartekmp/osmosmjerka/pull/151),
  [`b5d015c`](https://github.com/bartekmp/osmosmjerka/commit/b5d015cfc4149a2412447d994fe4d930108c3a45))

- **backend**: Improve crossword generation reliability with retry logic
  ([#151](https://github.com/bartekmp/osmosmjerka/pull/151),
  [`b5d015c`](https://github.com/bartekmp/osmosmjerka/commit/b5d015cfc4149a2412447d994fe4d930108c3a45))

- **crossword**: Clear red highlight when cells are emptied
  ([#151](https://github.com/bartekmp/osmosmjerka/pull/151),
  [`b5d015c`](https://github.com/bartekmp/osmosmjerka/commit/b5d015cfc4149a2412447d994fe4d930108c3a45))

- **crossword**: Fix session completion bug and add blinking cursor
  ([#151](https://github.com/bartekmp/osmosmjerka/pull/151),
  [`b5d015c`](https://github.com/bartekmp/osmosmjerka/commit/b5d015cfc4149a2412447d994fe4d930108c3a45))

- **crossword**: Preserve direction when typing through intersections
  ([#151](https://github.com/bartekmp/osmosmjerka/pull/151),
  [`b5d015c`](https://github.com/bartekmp/osmosmjerka/commit/b5d015cfc4149a2412447d994fe4d930108c3a45))

- **frontend**: Disable export button for crossword game type
  ([#151](https://github.com/bartekmp/osmosmjerka/pull/151),
  [`b5d015c`](https://github.com/bartekmp/osmosmjerka/commit/b5d015cfc4149a2412447d994fe4d930108c3a45))

- **teacher**: Hide show_translations toggle for crossword mode
  ([#151](https://github.com/bartekmp/osmosmjerka/pull/151),
  [`b5d015c`](https://github.com/bartekmp/osmosmjerka/commit/b5d015cfc4149a2412447d994fe4d930108c3a45))

- **ui**: Hide GameTypeSelector on admin pages
  ([#151](https://github.com/bartekmp/osmosmjerka/pull/151),
  [`b5d015c`](https://github.com/bartekmp/osmosmjerka/commit/b5d015cfc4149a2412447d994fe4d930108c3a45))

### Chores

- **backend**: Remove dead migrations module
  ([#151](https://github.com/bartekmp/osmosmjerka/pull/151),
  [`b5d015c`](https://github.com/bartekmp/osmosmjerka/commit/b5d015cfc4149a2412447d994fe4d930108c3a45))

### Feature

- Crosswords puzzle ([#151](https://github.com/bartekmp/osmosmjerka/pull/151),
  [`b5d015c`](https://github.com/bartekmp/osmosmjerka/commit/b5d015cfc4149a2412447d994fe4d930108c3a45))

### Features

- Add crossword clue display to PhraseList
  ([#151](https://github.com/bartekmp/osmosmjerka/pull/151),
  [`b5d015c`](https://github.com/bartekmp/osmosmjerka/commit/b5d015cfc4149a2412447d994fe4d930108c3a45))

- Add crossword puzzle mode backend foundation
  ([#151](https://github.com/bartekmp/osmosmjerka/pull/151),
  [`b5d015c`](https://github.com/bartekmp/osmosmjerka/commit/b5d015cfc4149a2412447d994fe4d930108c3a45))

- Add crossword puzzle mode frontend components
  ([#151](https://github.com/bartekmp/osmosmjerka/pull/151),
  [`b5d015c`](https://github.com/bartekmp/osmosmjerka/commit/b5d015cfc4149a2412447d994fe4d930108c3a45))

- Add game type filter to Statistics Dashboard high scores
  ([#151](https://github.com/bartekmp/osmosmjerka/pull/151),
  [`b5d015c`](https://github.com/bartekmp/osmosmjerka/commit/b5d015cfc4149a2412447d994fe4d930108c3a45))

- Add game type selection to Teacher Mode puzzle creation
  ([#151](https://github.com/bartekmp/osmosmjerka/pull/151),
  [`b5d015c`](https://github.com/bartekmp/osmosmjerka/commit/b5d015cfc4149a2412447d994fe4d930108c3a45))

- Implement game type routing and restore layout
  ([#151](https://github.com/bartekmp/osmosmjerka/pull/151),
  [`b5d015c`](https://github.com/bartekmp/osmosmjerka/commit/b5d015cfc4149a2412447d994fe4d930108c3a45))

- Implement Round 2 Crossword refinements ([#151](https://github.com/bartekmp/osmosmjerka/pull/151),
  [`b5d015c`](https://github.com/bartekmp/osmosmjerka/commit/b5d015cfc4149a2412447d994fe4d930108c3a45))

- Implement Round 3 Crossword hint refinements
  ([#151](https://github.com/bartekmp/osmosmjerka/pull/151),
  [`b5d015c`](https://github.com/bartekmp/osmosmjerka/commit/b5d015cfc4149a2412447d994fe4d930108c3a45))

- Implement Round 4 Crossword refinements ([#151](https://github.com/bartekmp/osmosmjerka/pull/151),
  [`b5d015c`](https://github.com/bartekmp/osmosmjerka/commit/b5d015cfc4149a2412447d994fe4d930108c3a45))

- Implement Round 4.5 Crossword refinements
  ([#151](https://github.com/bartekmp/osmosmjerka/pull/151),
  [`b5d015c`](https://github.com/bartekmp/osmosmjerka/commit/b5d015cfc4149a2412447d994fe4d930108c3a45))

- Integrate crossword mode into puzzle generation pipeline
  ([#151](https://github.com/bartekmp/osmosmjerka/pull/151),
  [`b5d015c`](https://github.com/bartekmp/osmosmjerka/commit/b5d015cfc4149a2412447d994fe4d930108c3a45))

- Move GameTypeSelector to header bar with icon-only display
  ([#151](https://github.com/bartekmp/osmosmjerka/pull/151),
  [`b5d015c`](https://github.com/bartekmp/osmosmjerka/commit/b5d015cfc4149a2412447d994fe4d930108c3a45))

- Wire up GameTypeSelector and CrosswordGrid in UI
  ([#151](https://github.com/bartekmp/osmosmjerka/pull/151),
  [`b5d015c`](https://github.com/bartekmp/osmosmjerka/commit/b5d015cfc4149a2412447d994fe4d930108c3a45))

- **crossword**: Add cell buffer validation for phrase spacing
  ([#151](https://github.com/bartekmp/osmosmjerka/pull/151),
  [`b5d015c`](https://github.com/bartekmp/osmosmjerka/commit/b5d015cfc4149a2412447d994fe4d930108c3a45))

- **crossword**: Add intersection click toggle for direction switching
  ([#151](https://github.com/bartekmp/osmosmjerka/pull/151),
  [`b5d015c`](https://github.com/bartekmp/osmosmjerka/commit/b5d015cfc4149a2412447d994fe4d930108c3a45))

- **crossword**: Implement minimum phrase count validation
  ([#151](https://github.com/bartekmp/osmosmjerka/pull/151),
  [`b5d015c`](https://github.com/bartekmp/osmosmjerka/commit/b5d015cfc4149a2412447d994fe4d930108c3a45))

- **teacher**: Refine hint buttons to match game parity and fix global logo click behavior
  ([#151](https://github.com/bartekmp/osmosmjerka/pull/151),
  [`b5d015c`](https://github.com/bartekmp/osmosmjerka/commit/b5d015cfc4149a2412447d994fe4d930108c3a45))

### Performance Improvements

- **teacher**: Implement lazy loading for phrase selection list
  ([#151](https://github.com/bartekmp/osmosmjerka/pull/151),
  [`b5d015c`](https://github.com/bartekmp/osmosmjerka/commit/b5d015cfc4149a2412447d994fe4d930108c3a45))

### Refactoring

- **backend**: Reorganize grid_generator into modular structure
  ([#151](https://github.com/bartekmp/osmosmjerka/pull/151),
  [`b5d015c`](https://github.com/bartekmp/osmosmjerka/commit/b5d015cfc4149a2412447d994fe4d930108c3a45))

- **backend**: Use independent submodule imports for grid_generator
  ([#151](https://github.com/bartekmp/osmosmjerka/pull/151),
  [`b5d015c`](https://github.com/bartekmp/osmosmjerka/commit/b5d015cfc4149a2412447d994fe4d930108c3a45))

### Testing

- Add unit tests for GameTypeSelector, CrosswordGrid, and game_type API
  ([#151](https://github.com/bartekmp/osmosmjerka/pull/151),
  [`b5d015c`](https://github.com/bartekmp/osmosmjerka/commit/b5d015cfc4149a2412447d994fe4d930108c3a45))

- **backend**: Add unit tests for crossword generation retry logic
  ([#151](https://github.com/bartekmp/osmosmjerka/pull/151),
  [`b5d015c`](https://github.com/bartekmp/osmosmjerka/commit/b5d015cfc4149a2412447d994fe4d930108c3a45))

- **crossword**: Add unit tests for CrosswordCell component
  ([#151](https://github.com/bartekmp/osmosmjerka/pull/151),
  [`b5d015c`](https://github.com/bartekmp/osmosmjerka/commit/b5d015cfc4149a2412447d994fe4d930108c3a45))


## v1.39.5 (2026-01-20)

### Improvement

- Meaningful add rows status messages ([#150](https://github.com/bartekmp/osmosmjerka/pull/150),
  [`80a5586`](https://github.com/bartekmp/osmosmjerka/commit/80a5586c3d982ceb9721596a6b193811d02827ff))


## v1.39.4 (2026-01-17)

### Bug Fixes

- Version injection to the frontend build and tests
  ([`175bae0`](https://github.com/bartekmp/osmosmjerka/commit/175bae0d5634a23fc4f0f6d6192247acdf7bf9e2))

### Continuous Integration

- Inject proper frontend version to the build
  ([`64ac729`](https://github.com/bartekmp/osmosmjerka/commit/64ac72916c2c5e58b333300bd1145eb3de413e16))


## v1.39.3 (2026-01-17)

### Documentation

- Update README and screenshots ([#148](https://github.com/bartekmp/osmosmjerka/pull/148),
  [`efbdc78`](https://github.com/bartekmp/osmosmjerka/commit/efbdc786a1415a348b247295d91ee0da434bad6a))

### Enhancement

- Cookie consent ([#149](https://github.com/bartekmp/osmosmjerka/pull/149),
  [`42be5b7`](https://github.com/bartekmp/osmosmjerka/commit/42be5b700d58535784f9357e0dabb7b4096b63ae))


## v1.39.2 (2026-01-14)

### Bug Fixes

- Wrong repository for image promotion
  ([`660c10e`](https://github.com/bartekmp/osmosmjerka/commit/660c10e231908ade4d4cb6224b2de1bbe8c5aed7))


## v1.39.1 (2026-01-14)

### Continuous Integration

- Trigger Jenkins build with a GH Actions webhook
  ([#146](https://github.com/bartekmp/osmosmjerka/pull/146),
  [`21baef2`](https://github.com/bartekmp/osmosmjerka/commit/21baef252432392f543f30f2847a6e2ce20a0a58))

### Enhancement

- Add type annotations and pydantic schemas
  ([#147](https://github.com/bartekmp/osmosmjerka/pull/147),
  [`8f8c190`](https://github.com/bartekmp/osmosmjerka/commit/8f8c1907c499ac1517db2d36c609a89af090d309))

- Add unit tests for cache and config logging
  ([#147](https://github.com/bartekmp/osmosmjerka/pull/147),
  [`8f8c190`](https://github.com/bartekmp/osmosmjerka/commit/8f8c1907c499ac1517db2d36c609a89af090d309))

- Fix SQL Injections, preserve exception stack traces
  ([#147](https://github.com/bartekmp/osmosmjerka/pull/147),
  [`8f8c190`](https://github.com/bartekmp/osmosmjerka/commit/8f8c1907c499ac1517db2d36c609a89af090d309))

- Silence linter warnings ([#147](https://github.com/bartekmp/osmosmjerka/pull/147),
  [`8f8c190`](https://github.com/bartekmp/osmosmjerka/commit/8f8c1907c499ac1517db2d36c609a89af090d309))

### Improvement

- Refactor backend ([#147](https://github.com/bartekmp/osmosmjerka/pull/147),
  [`8f8c190`](https://github.com/bartekmp/osmosmjerka/commit/8f8c1907c499ac1517db2d36c609a89af090d309))


## v1.39.0 (2026-01-13)

### Continuous Integration

- Do not build docker image in Jenkins ([#144](https://github.com/bartekmp/osmosmjerka/pull/144),
  [`05c98e3`](https://github.com/bartekmp/osmosmjerka/commit/05c98e3f6d510800685205a896794eb865c7b18c))

### Feature

- What's new popup, test refactoring ([#145](https://github.com/bartekmp/osmosmjerka/pull/145),
  [`c913a9a`](https://github.com/bartekmp/osmosmjerka/commit/c913a9ab1898f8b1c96e04a6a10c0e0736c6a585))


## v1.38.1 (2026-01-08)

### Enhancement

- Unify admin dashboard design and restore browse records features
  ([#143](https://github.com/bartekmp/osmosmjerka/pull/143),
  [`8a29ba5`](https://github.com/bartekmp/osmosmjerka/commit/8a29ba56ce3d8686ed29e5c297fe77a6b0f44cfa))


## v1.38.0 (2026-01-07)

### Feature

- Improve mobile responsiveness, add header and controls
  ([#142](https://github.com/bartekmp/osmosmjerka/pull/142),
  [`b0e8cdc`](https://github.com/bartekmp/osmosmjerka/commit/b0e8cdc1c0a626c3a48af8f1ea11775fd422ecb1))


## v1.37.0 (2026-01-06)

### Bug Fixes

- Add unit tests ([#141](https://github.com/bartekmp/osmosmjerka/pull/141),
  [`2adb36d`](https://github.com/bartekmp/osmosmjerka/commit/2adb36d1a87b6711c99a3e238caebe6bc12267c7))

- Check static directory exists before mounting (CI fix)
  ([#141](https://github.com/bartekmp/osmosmjerka/pull/141),
  [`2adb36d`](https://github.com/bartekmp/osmosmjerka/commit/2adb36d1a87b6711c99a3e238caebe6bc12267c7))

### Feature

- Add Teacher notifications ([#141](https://github.com/bartekmp/osmosmjerka/pull/141),
  [`2adb36d`](https://github.com/bartekmp/osmosmjerka/commit/2adb36d1a87b6711c99a3e238caebe6bc12267c7))

- Enhanced assignment system & My Study view
  ([#141](https://github.com/bartekmp/osmosmjerka/pull/141),
  [`2adb36d`](https://github.com/bartekmp/osmosmjerka/commit/2adb36d1a87b6711c99a3e238caebe6bc12267c7))

- Enhanced Study Groups and "My Study" Experience
  ([#141](https://github.com/bartekmp/osmosmjerka/pull/141),
  [`2adb36d`](https://github.com/bartekmp/osmosmjerka/commit/2adb36d1a87b6711c99a3e238caebe6bc12267c7))

- Student groups ([#141](https://github.com/bartekmp/osmosmjerka/pull/141),
  [`2adb36d`](https://github.com/bartekmp/osmosmjerka/commit/2adb36d1a87b6711c99a3e238caebe6bc12267c7))

- Teacher mode ([#141](https://github.com/bartekmp/osmosmjerka/pull/141),
  [`2adb36d`](https://github.com/bartekmp/osmosmjerka/commit/2adb36d1a87b6711c99a3e238caebe6bc12267c7))


## v1.36.1 (2025-12-29)

### Chores

- **deps**: Pin dependencies ([#140](https://github.com/bartekmp/osmosmjerka/pull/140),
  [`1e771ac`](https://github.com/bartekmp/osmosmjerka/commit/1e771aca6d30b137e4efe33b98e8c9698f41f460))


## v1.36.0 (2025-12-28)

### Feature

- Improved mobile UI, tweaks to desktop frontend
  ([#139](https://github.com/bartekmp/osmosmjerka/pull/139),
  [`23de795`](https://github.com/bartekmp/osmosmjerka/commit/23de795134251924baa77b98cbb12390e504eccd))


## v1.35.18 (2025-12-22)

### Bug Fixes

- Renovate cron format
  ([`fd10669`](https://github.com/bartekmp/osmosmjerka/commit/fd10669ee7caea50d8a0f837156aa62280e4eea7))


## v1.35.17 (2025-12-22)

### Chores

- Trigger renovate once a month
  ([`0d0ac7c`](https://github.com/bartekmp/osmosmjerka/commit/0d0ac7c62c48fbff220f3333eb275a80b802db27))


## v1.35.16 (2025-12-22)

### Chores

- **deps**: Update actions/create-github-app-token action to v2
  ([#137](https://github.com/bartekmp/osmosmjerka/pull/137),
  [`939b4d1`](https://github.com/bartekmp/osmosmjerka/commit/939b4d108bf5e0c4c35f96d48785dec2958a1128))


## v1.35.15 (2025-12-22)

### Chores

- **deps**: Update actions/checkout action to v6
  ([#136](https://github.com/bartekmp/osmosmjerka/pull/136),
  [`2f659fd`](https://github.com/bartekmp/osmosmjerka/commit/2f659fddae5c9cad538daf20297c9ffc51711a32))


## v1.35.14 (2025-12-21)

### Chores

- **deps**: Update dependency pytest to v9
  ([#127](https://github.com/bartekmp/osmosmjerka/pull/127),
  [`af36ea6`](https://github.com/bartekmp/osmosmjerka/commit/af36ea6dbc9f0be42111d1560621fa911d388931))


## v1.35.13 (2025-12-21)

### Bug Fixes

- Renovate breaking change prefix
  ([`c09c71f`](https://github.com/bartekmp/osmosmjerka/commit/c09c71fbc70a075ea67a0d1991490e064cde2c0d))


## v1.35.12 (2025-12-21)

### Bug Fixes

- Refactor deprecated md prop of MUI ([#135](https://github.com/bartekmp/osmosmjerka/pull/135),
  [`51d151e`](https://github.com/bartekmp/osmosmjerka/commit/51d151ee8955dddc00d68eb0c01573dd71e55f21))


## v1.35.11 (2025-12-21)

### Chores

- **deps**: Update python dependencies ([#134](https://github.com/bartekmp/osmosmjerka/pull/134),
  [`6187cf3`](https://github.com/bartekmp/osmosmjerka/commit/6187cf3da0d805c2138b38e09d178bc6586d9cf2))


## v1.35.10 (2025-12-21)

### Chores

- **deps**: Update dependency uvicorn to v0.39.0
  ([#133](https://github.com/bartekmp/osmosmjerka/pull/133),
  [`da5846e`](https://github.com/bartekmp/osmosmjerka/commit/da5846e4c81f618d67b86e77340b0f5af69953ec))

### Improvement

- Build docker image in GH Actions ([#131](https://github.com/bartekmp/osmosmjerka/pull/131),
  [`1e52334`](https://github.com/bartekmp/osmosmjerka/commit/1e52334106ede3988876f5dbe4be5f6e029ee98e))

- Container builds ([#131](https://github.com/bartekmp/osmosmjerka/pull/131),
  [`1e52334`](https://github.com/bartekmp/osmosmjerka/commit/1e52334106ede3988876f5dbe4be5f6e029ee98e))

- Remove creating .env file from Jenkins build, add missing env vars in README
  ([#131](https://github.com/bartekmp/osmosmjerka/pull/131),
  [`1e52334`](https://github.com/bartekmp/osmosmjerka/commit/1e52334106ede3988876f5dbe4be5f6e029ee98e))


## v1.35.9 (2025-12-21)

### Chores

- **deps**: Update dependency reportlab to v4.4.7
  ([#132](https://github.com/bartekmp/osmosmjerka/pull/132),
  [`94c05e3`](https://github.com/bartekmp/osmosmjerka/commit/94c05e3b8316b62b3ec4ebda63a93b09797a5e07))


## v1.35.8 (2025-12-20)

### Bug Fixes

- Remove unnecessary checkout step
  ([`7dbf474`](https://github.com/bartekmp/osmosmjerka/commit/7dbf4743e8bcce219e4eb05077f6daaa48a952ab))


## v1.35.7 (2025-12-20)

### Bug Fixes

- Disable removing Learn This Later phrase list
  ([#130](https://github.com/bartekmp/osmosmjerka/pull/130),
  [`0f93166`](https://github.com/bartekmp/osmosmjerka/commit/0f93166a4b372cd403e9ba04c4f590141db7c492))

### Continuous Integration

- Ensure the branch is set to main
  ([`04c0821`](https://github.com/bartekmp/osmosmjerka/commit/04c082153caedf8bd74ce37b5a3e58c229a0be49))


## v1.35.6 (2025-12-20)

### Chores

- **deps**: Update dependency fastapi to v0.126.0
  ([#129](https://github.com/bartekmp/osmosmjerka/pull/129),
  [`cd2d453`](https://github.com/bartekmp/osmosmjerka/commit/cd2d4537f84bbd0f5e40750affe264a9b6884557))


## v1.35.5 (2025-12-20)

### Chores

- **deps**: Update python dependencies ([#128](https://github.com/bartekmp/osmosmjerka/pull/128),
  [`060aaf7`](https://github.com/bartekmp/osmosmjerka/commit/060aaf7393fcb05356f0470011ca67b3759e202c))

### Continuous Integration

- Merge semrel actions
  ([`e9557cf`](https://github.com/bartekmp/osmosmjerka/commit/e9557cf72ae3a03dd0e394964a924074904aecba))


## v1.35.4 (2025-12-19)

### Bug Fixes

- Add debug logs for token evaluation
  ([`6567601`](https://github.com/bartekmp/osmosmjerka/commit/6567601b50e84de777335ebfa4070fb339ce5557))

- Add permissions to push tags
  ([`93dedef`](https://github.com/bartekmp/osmosmjerka/commit/93dedef365925bbed0d4a38a63666bf2d5a3fb0d))

- Semrel parameters
  ([`5a5d5d3`](https://github.com/bartekmp/osmosmjerka/commit/5a5d5d30101254cf2c634de9cd0429d6c7e23817))

- Use git config values for GH App
  ([`06581ec`](https://github.com/bartekmp/osmosmjerka/commit/06581ece829cde472fda929c00d0c460d5dfd9c6))

- Use GitHub App to generate valid permission token for tags push
  ([`09f4041`](https://github.com/bartekmp/osmosmjerka/commit/09f4041274f25287d36dc1b3fa547780a96547fd))

- Use proper names for the permission fields
  ([`cdc8be1`](https://github.com/bartekmp/osmosmjerka/commit/cdc8be116af523f2a90179ea34a7927dadcff8f2))

### Continuous Integration

- Migrate semantic versioning from Jenkins to GH Actions
  ([#126](https://github.com/bartekmp/osmosmjerka/pull/126),
  [`4334f69`](https://github.com/bartekmp/osmosmjerka/commit/4334f6903df8049b8059988f3d124fb48d219b4c))


## v1.35.3 (2025-12-19)

### Improvement

- Add valid CORS headers, add other security headers, add DB pool settings
  ([#125](https://github.com/bartekmp/osmosmjerka/pull/125),
  [`316d314`](https://github.com/bartekmp/osmosmjerka/commit/316d314245ac006b99bae5966044b2a6428ae35d))

- API and DB tweaks ([#125](https://github.com/bartekmp/osmosmjerka/pull/125),
  [`316d314`](https://github.com/bartekmp/osmosmjerka/commit/316d314245ac006b99bae5966044b2a6428ae35d))

- Sanitize errors, set upload size limits, add IP-based rate limiting for anonymous users
  ([#125](https://github.com/bartekmp/osmosmjerka/pull/125),
  [`316d314`](https://github.com/bartekmp/osmosmjerka/commit/316d314245ac006b99bae5966044b2a6428ae35d))


## v1.35.2 (2025-12-18)

### Chores

- Update Renovate configuration with additional rules
  ([#121](https://github.com/bartekmp/osmosmjerka/pull/121),
  [`57dba66`](https://github.com/bartekmp/osmosmjerka/commit/57dba6630659566f03e1c271041ea36e7005b45c))

- **config**: Migrate config renovate.json
  ([#122](https://github.com/bartekmp/osmosmjerka/pull/122),
  [`9ae463c`](https://github.com/bartekmp/osmosmjerka/commit/9ae463ccfe27446d727cdd9637ac0f8aed5bbda5))

### Continuous Integration

- Format code ([#123](https://github.com/bartekmp/osmosmjerka/pull/123),
  [`49fef3b`](https://github.com/bartekmp/osmosmjerka/commit/49fef3bb9da31ade6ec232899fa4922debae83f7))

- Pre-commit hook for staged files only ([#123](https://github.com/bartekmp/osmosmjerka/pull/123),
  [`49fef3b`](https://github.com/bartekmp/osmosmjerka/commit/49fef3bb9da31ade6ec232899fa4922debae83f7))

### Enhancement

- Fix login token expiry handling, improve error messages from API
  ([#124](https://github.com/bartekmp/osmosmjerka/pull/124),
  [`b8221d7`](https://github.com/bartekmp/osmosmjerka/commit/b8221d7e2802945a0476369259ce4794b187ba21))

- Fix login tokin expiry handling, improve error messages from API
  ([#124](https://github.com/bartekmp/osmosmjerka/pull/124),
  [`b8221d7`](https://github.com/bartekmp/osmosmjerka/commit/b8221d7e2802945a0476369259ce4794b187ba21))

- Improve returning JSON responses from API
  ([#124](https://github.com/bartekmp/osmosmjerka/pull/124),
  [`b8221d7`](https://github.com/bartekmp/osmosmjerka/commit/b8221d7e2802945a0476369259ce4794b187ba21))


## v1.35.1 (2025-12-16)

### Chores

- Bump version to 1.35.1 ([#120](https://github.com/bartekmp/osmosmjerka/pull/120),
  [`a9991d0`](https://github.com/bartekmp/osmosmjerka/commit/a9991d0f586ec3cb88a029135e07ddc7033a2f6a))

### Refactoring

- Fix user extraction in rate limiting decorator
  ([#119](https://github.com/bartekmp/osmosmjerka/pull/119),
  [`4439cce`](https://github.com/bartekmp/osmosmjerka/commit/4439cce4922aafafaf007177f822cd06aae451f4))

- Split game_api into module ([#119](https://github.com/bartekmp/osmosmjerka/pull/119),
  [`4439cce`](https://github.com/bartekmp/osmosmjerka/commit/4439cce4922aafafaf007177f822cd06aae451f4))

- Split grid_generator into module ([#119](https://github.com/bartekmp/osmosmjerka/pull/119),
  [`4439cce`](https://github.com/bartekmp/osmosmjerka/commit/4439cce4922aafafaf007177f822cd06aae451f4))

- Turn database.py into module ([#119](https://github.com/bartekmp/osmosmjerka/pull/119),
  [`4439cce`](https://github.com/bartekmp/osmosmjerka/commit/4439cce4922aafafaf007177f822cd06aae451f4))

- Unify suggested port to 3210 ([#119](https://github.com/bartekmp/osmosmjerka/pull/119),
  [`4439cce`](https://github.com/bartekmp/osmosmjerka/commit/4439cce4922aafafaf007177f822cd06aae451f4))


## v1.35.0 (2025-12-15)

### Bug Fixes

- Prevent infinite loop in Learn This Later button
  ([#118](https://github.com/bartekmp/osmosmjerka/pull/118),
  [`32570fd`](https://github.com/bartekmp/osmosmjerka/commit/32570fd40f0301d6e41e0cfcc8fe531022318f80))

### Feature

- Add batch import, list sharing, and statistics
  ([#118](https://github.com/bartekmp/osmosmjerka/pull/118),
  [`32570fd`](https://github.com/bartekmp/osmosmjerka/commit/32570fd40f0301d6e41e0cfcc8fe531022318f80))

- Add PrivateListManager UI component ([#118](https://github.com/bartekmp/osmosmjerka/pull/118),
  [`32570fd`](https://github.com/bartekmp/osmosmjerka/commit/32570fd40f0301d6e41e0cfcc8fe531022318f80))

- Private phrase lists ([#118](https://github.com/bartekmp/osmosmjerka/pull/118),
  [`32570fd`](https://github.com/bartekmp/osmosmjerka/commit/32570fd40f0301d6e41e0cfcc8fe531022318f80))

- UI for batch import, list sharing, and statistics
  ([#118](https://github.com/bartekmp/osmosmjerka/pull/118),
  [`32570fd`](https://github.com/bartekmp/osmosmjerka/commit/32570fd40f0301d6e41e0cfcc8fe531022318f80))

- Update readme with user defined lists feature
  ([#118](https://github.com/bartekmp/osmosmjerka/pull/118),
  [`32570fd`](https://github.com/bartekmp/osmosmjerka/commit/32570fd40f0301d6e41e0cfcc8fe531022318f80))

- User-defined Phrase Lists ([#118](https://github.com/bartekmp/osmosmjerka/pull/118),
  [`32570fd`](https://github.com/bartekmp/osmosmjerka/commit/32570fd40f0301d6e41e0cfcc8fe531022318f80))

- Wire PrivateListManager to entry API ([#118](https://github.com/bartekmp/osmosmjerka/pull/118),
  [`32570fd`](https://github.com/bartekmp/osmosmjerka/commit/32570fd40f0301d6e41e0cfcc8fe531022318f80))


## v1.34.6 (2025-12-13)

### Chores

- **deps**: Update dependency fastapi to v0.123.10
  ([#116](https://github.com/bartekmp/osmosmjerka/pull/116),
  [`3e1f8ae`](https://github.com/bartekmp/osmosmjerka/commit/3e1f8ae63da3e82f816fea6060cbe216bdd6b9c9))

- **deps**: Update dependency fastapi to v0.124.0
  ([#117](https://github.com/bartekmp/osmosmjerka/pull/117),
  [`7ae1ddf`](https://github.com/bartekmp/osmosmjerka/commit/7ae1ddf03d1c521bd98e46447ae7d293a4acefb5))

- **deps**: Update python dependencies
  ([`d1d77e5`](https://github.com/bartekmp/osmosmjerka/commit/d1d77e524e4cadcc3e6e4d976336a5c412a1b27a))


## v1.34.5 (2025-12-05)

### Chores

- **deps**: Update python dependencies ([#115](https://github.com/bartekmp/osmosmjerka/pull/115),
  [`644367a`](https://github.com/bartekmp/osmosmjerka/commit/644367a57c3469a9c78493377dcc28fe7441635f))


## v1.34.4 (2025-12-03)

### Chores

- **deps**: Update node.js to v24 ([#114](https://github.com/bartekmp/osmosmjerka/pull/114),
  [`db4fba0`](https://github.com/bartekmp/osmosmjerka/commit/db4fba0dd460ece184dbd64b9cdc0f4adacfba82))

- **deps**: Update python dependencies ([#113](https://github.com/bartekmp/osmosmjerka/pull/113),
  [`20c82e0`](https://github.com/bartekmp/osmosmjerka/commit/20c82e081723299138db56fdd087e976c36f7969))


## v1.34.3 (2025-11-25)

### Bugfix

- Add necessary build packages for asyncpg
  ([#112](https://github.com/bartekmp/osmosmjerka/pull/112),
  [`910f71a`](https://github.com/bartekmp/osmosmjerka/commit/910f71a6432d1ca009495f97d4ad4e9629068740))


## v1.34.2 (2025-11-25)

### Chores

- **deps**: Update python dependencies ([#111](https://github.com/bartekmp/osmosmjerka/pull/111),
  [`91c1629`](https://github.com/bartekmp/osmosmjerka/commit/91c16296b7d1f8e251f4e70ae60e6af4a84f9d03))

- **deps**: Update python dependencies ([#109](https://github.com/bartekmp/osmosmjerka/pull/109),
  [`7f0885f`](https://github.com/bartekmp/osmosmjerka/commit/7f0885fd15a718cf26ca01af5b98eb56bc765942))

### Continuous Integration

- Update match managers
  ([`1e4ca5d`](https://github.com/bartekmp/osmosmjerka/commit/1e4ca5db8f67a71cd58c9e65685333b16b18f96d))


## v1.34.1 (2025-10-18)

### Chores

- **deps**: Update actions/setup-node action to v6
  ([#105](https://github.com/bartekmp/osmosmjerka/pull/105),
  [`ab466a6`](https://github.com/bartekmp/osmosmjerka/commit/ab466a6fdf9a9ec0b0560bf0329ce9ea9cd5c31f))

- **deps**: Update dependency eslint-plugin-react-hooks to v7
  ([#103](https://github.com/bartekmp/osmosmjerka/pull/103),
  [`1c01d75`](https://github.com/bartekmp/osmosmjerka/commit/1c01d75e7cf274c4f396c5c38215a0b126f94274))

- **deps**: Update dependency isort to v7 ([#104](https://github.com/bartekmp/osmosmjerka/pull/104),
  [`dd3183c`](https://github.com/bartekmp/osmosmjerka/commit/dd3183c04094b85d010736fedddcde4e7b9c6f0b))

- **deps**: Update dependency pillow to v12
  ([#107](https://github.com/bartekmp/osmosmjerka/pull/107),
  [`0499d30`](https://github.com/bartekmp/osmosmjerka/commit/0499d30780ba1a09fc32c28c43f4f2d84ae21a62))

- **deps**: Update dependency semantic-release to v25
  ([#106](https://github.com/bartekmp/osmosmjerka/pull/106),
  [`bc9f4ad`](https://github.com/bartekmp/osmosmjerka/commit/bc9f4ad67b407196eaae21acf9b109e3eccc3788))

- **deps**: Update python dependencies
  ([`89a7ee4`](https://github.com/bartekmp/osmosmjerka/commit/89a7ee4362c16d65d924b8e0bc9b0d3ecf18ac9c))

- **deps**: Update python docker tag to v3.14
  ([#102](https://github.com/bartekmp/osmosmjerka/pull/102),
  [`9c19997`](https://github.com/bartekmp/osmosmjerka/commit/9c1999741bb0b9b213f1a4f8092f128c6bebdd3c))

### Continuous Integration

- Improve renovate rules
  ([`8d17486`](https://github.com/bartekmp/osmosmjerka/commit/8d17486ac11da5bba771e2a4383a51f38920be7c))


## v1.34.0 (2025-10-02)

### Feature

- Allow admins to set the scoring rules ([#101](https://github.com/bartekmp/osmosmjerka/pull/101),
  [`b4e72f3`](https://github.com/bartekmp/osmosmjerka/commit/b4e72f315d43cd7065f3cf1e0be73dd6da235f78))


## v1.33.4 (2025-10-02)

### Bugfix

- Fix score calculation for anonymous users
  ([#100](https://github.com/bartekmp/osmosmjerka/pull/100),
  [`0a5a468`](https://github.com/bartekmp/osmosmjerka/commit/0a5a4685eaf0e64c672dfbee1095ae7c082b7849))

### Improvement

- Reorganize CSS files, deduplicate styles, use MUI props
  ([#99](https://github.com/bartekmp/osmosmjerka/pull/99),
  [`d5b9551`](https://github.com/bartekmp/osmosmjerka/commit/d5b9551038d0895fe07d7619bd9d77dc9b1a8fee))

- Split App.css into smaller units ([#99](https://github.com/bartekmp/osmosmjerka/pull/99),
  [`d5b9551`](https://github.com/bartekmp/osmosmjerka/commit/d5b9551038d0895fe07d7619bd9d77dc9b1a8fee))


## v1.33.3 (2025-10-02)

### Bug Fixes

- Change log config variable name
  ([`06618e4`](https://github.com/bartekmp/osmosmjerka/commit/06618e4a2e5817030087bd8a95a0cbfbdee27919))

### Noissue

- Strip image tag in promotion pipeline
  ([`52050e8`](https://github.com/bartekmp/osmosmjerka/commit/52050e8e4795e6e81ecc2e3b820c90621bcadd87))


## v1.33.2 (2025-10-02)

### Chores

- **deps**: Update dependency eslint-plugin-react-hooks to v6
  ([#97](https://github.com/bartekmp/osmosmjerka/pull/97),
  [`be9dc89`](https://github.com/bartekmp/osmosmjerka/commit/be9dc89aef7887fb38f21532ce45bfd9e94305a5))

- **deps**: Update dependency isort to v6.1.0
  ([#96](https://github.com/bartekmp/osmosmjerka/pull/96),
  [`b76e5d9`](https://github.com/bartekmp/osmosmjerka/commit/b76e5d9eb2f33c62c31b47675b6a36ae2a490398))

### Enhancement

- Improve backend logging, add json log format for prod and plain text for dev
  ([#98](https://github.com/bartekmp/osmosmjerka/pull/98),
  [`a16e593`](https://github.com/bartekmp/osmosmjerka/commit/a16e5932645fd188024e51fbf6f8917bf6b3235c))

### Noissue

- Fix readme
  ([`5525b1d`](https://github.com/bartekmp/osmosmjerka/commit/5525b1d68f6e4e8ec12ca1f79f9584e5185fdb1b))


## v1.33.1 (2025-10-01)

### Bug Fixes

- **deps**: Update dependency react-i18next to v16
  ([#94](https://github.com/bartekmp/osmosmjerka/pull/94),
  [`7783950`](https://github.com/bartekmp/osmosmjerka/commit/778395058578522a14900e4fb8e8ef6010a5a550))

### Chores

- Add renovate.json config
  ([`ac67cf4`](https://github.com/bartekmp/osmosmjerka/commit/ac67cf46c2044298359689e176f74872e553cd20))

- **deps**: Update actions/checkout action to v5
  ([#86](https://github.com/bartekmp/osmosmjerka/pull/86),
  [`8f40e8e`](https://github.com/bartekmp/osmosmjerka/commit/8f40e8e4c49a5434e76488143159f2b1559b0b01))

- **deps**: Update actions/setup-node action to v5
  ([#88](https://github.com/bartekmp/osmosmjerka/pull/88),
  [`6a84138`](https://github.com/bartekmp/osmosmjerka/commit/6a841389fdff0d23b44908aff3071e706c885936))

- **deps**: Update actions/setup-python action to v6
  ([#89](https://github.com/bartekmp/osmosmjerka/pull/89),
  [`2bad43e`](https://github.com/bartekmp/osmosmjerka/commit/2bad43ee4d8fa88ba2424aefa5e2b2e0e8c9dd22))

- **deps**: Update all non-major dependencies
  ([#85](https://github.com/bartekmp/osmosmjerka/pull/85),
  [`b4e01ce`](https://github.com/bartekmp/osmosmjerka/commit/b4e01ce6ac1711a8aa76a93b77ac404f3acda9fc))

- **deps**: Update dependency bcrypt to v5 ([#90](https://github.com/bartekmp/osmosmjerka/pull/90),
  [`ce37a3c`](https://github.com/bartekmp/osmosmjerka/commit/ce37a3ceec76fb899a59327ffb8bf27ee07b279f))

- **deps**: Update dependency setuptools-scm to v9
  ([#91](https://github.com/bartekmp/osmosmjerka/pull/91),
  [`4a39c05`](https://github.com/bartekmp/osmosmjerka/commit/4a39c051aab085abc2ca6b43c32f964b0cd346d0))

- **deps**: Update node.js to v22 ([#92](https://github.com/bartekmp/osmosmjerka/pull/92),
  [`72c341a`](https://github.com/bartekmp/osmosmjerka/commit/72c341a9b4f23ba4047b4112a993f18c69ba605c))

- **deps**: Update postgres docker tag to v18
  ([#93](https://github.com/bartekmp/osmosmjerka/pull/93),
  [`fd93ff4`](https://github.com/bartekmp/osmosmjerka/commit/fd93ff49ca0815d1a464d3e20495dc056ba50bb7))

### Noissue

- Add renovate to allowed branch names
  ([`b1a7177`](https://github.com/bartekmp/osmosmjerka/commit/b1a7177a5e0c8f78eea17a7aa9758b2acb34f65e))

- Update and reorganize readme file ([#95](https://github.com/bartekmp/osmosmjerka/pull/95),
  [`3aeed43`](https://github.com/bartekmp/osmosmjerka/commit/3aeed43669ef0c9bc1f802317a10b6ba20421760))


## v1.33.0 (2025-10-01)

### Feature

- Add 8x8 difficulty, optimize score calculations using server requests
  ([#84](https://github.com/bartekmp/osmosmjerka/pull/84),
  [`393ba52`](https://github.com/bartekmp/osmosmjerka/commit/393ba525212d5985171180608cf18c0ba07692dc))


## v1.32.0 (2025-09-30)

### Feature

- Score counting rules and points breakdown ([#82](https://github.com/bartekmp/osmosmjerka/pull/82),
  [`8e03ce6`](https://github.com/bartekmp/osmosmjerka/commit/8e03ce60298316f4a47546dba385677ddd2277c7))


## v1.31.0 (2025-09-30)

### Feature

- Improved control panel in the admin dashboard
  ([#81](https://github.com/bartekmp/osmosmjerka/pull/81),
  [`87a5fc3`](https://github.com/bartekmp/osmosmjerka/commit/87a5fc332d28850c9518d9404e1cdca4b1d82614))


## v1.30.1 (2025-09-29)

### Bug

- Do not show splashscreen when directly accessing admin pages URL
  ([#80](https://github.com/bartekmp/osmosmjerka/pull/80),
  [`81e8424`](https://github.com/bartekmp/osmosmjerka/commit/81e84241543e3a3d2c1cf980f8e3392b5c241b52))


## v1.30.0 (2025-09-28)

### Feature

- Local pre-push CI parity hook for lint and format checks
  ([`0ea4167`](https://github.com/bartekmp/osmosmjerka/commit/0ea4167b7292205f521c47d8ce8cceea0c2e6ddc))

- Timer pause persistence with click-to-toggle UX
  ([`0ea4167`](https://github.com/bartekmp/osmosmjerka/commit/0ea4167b7292205f521c47d8ce8cceea0c2e6ddc))

### Improvement

- Added admin dashboard i18n entries across locales
  ([`0ea4167`](https://github.com/bartekmp/osmosmjerka/commit/0ea4167b7292205f521c47d8ce8cceea0c2e6ddc))

- Admin dashboard grouping, username chip, refreshed browse records title
  ([`0ea4167`](https://github.com/bartekmp/osmosmjerka/commit/0ea4167b7292205f521c47d8ce8cceea0c2e6ddc))


## v1.29.1 (2025-09-27)

### Enhancement

- When all hints are used, display "no hints" text, prolong the hint time to 5 sec
  ([#79](https://github.com/bartekmp/osmosmjerka/pull/79),
  [`25811ef`](https://github.com/bartekmp/osmosmjerka/commit/25811efaa0e9ff55d0fd8c64e2f745ebc8bd6477))


## v1.29.0 (2025-09-27)

### Feature

- Add splash screen when loading the game main page
  ([#78](https://github.com/bartekmp/osmosmjerka/pull/78),
  [`9d0f1f6`](https://github.com/bartekmp/osmosmjerka/commit/9d0f1f63c8ba99bd6706b37512858d2a5bd0c815))


## v1.28.4 (2025-09-26)

### Bugfix

- The refresh button and category/difficulty dropdowns are disabled when no language set is
  available ([#77](https://github.com/bartekmp/osmosmjerka/pull/77),
  [`33eb8aa`](https://github.com/bartekmp/osmosmjerka/commit/33eb8aa54fa5fae1714903ffa725dd5089526f20))


## v1.28.3 (2025-09-26)

### Bugfix

- Always reset the score and the timer when reloading new puzzle
  ([#76](https://github.com/bartekmp/osmosmjerka/pull/76),
  [`ce50360`](https://github.com/bartekmp/osmosmjerka/commit/ce50360b221fb95aa049a106d5414b57b945234d))


## v1.28.2 (2025-09-26)

### Bug Fixes

- Setup the k8s secret for prod db cloning
  ([`357e1fe`](https://github.com/bartekmp/osmosmjerka/commit/357e1fe8174c29baadf4f5645f5d4d7734cb60ea))


## v1.28.1 (2025-09-25)

### Bug Fixes

- Use the kubeconfig during deployment stage in jenkinsfile for staging
  ([#75](https://github.com/bartekmp/osmosmjerka/pull/75),
  [`0c6e33a`](https://github.com/bartekmp/osmosmjerka/commit/0c6e33a8441d4e43b89920e532964eed0af58403))


## v1.28.0 (2025-09-25)

### Continuous Integration

- Use multistage deployment, with staging and production environments, add the promotion pipeline
  ([#73](https://github.com/bartekmp/osmosmjerka/pull/73),
  [`c0f79bf`](https://github.com/bartekmp/osmosmjerka/commit/c0f79bfeb260ebfeb3ccbf7af5b7ae84df251e15))

- Use multistage deployment, with staging and production environments, add the promotion pipeline
  ([#72](https://github.com/bartekmp/osmosmjerka/pull/72),
  [`fce19a6`](https://github.com/bartekmp/osmosmjerka/commit/fce19a6ca148dccbfee0baca3f3027ba995fb542))

- Use staging environment before prod, switch to Flux from Argo, create local mirror of the prod DB
  ([#73](https://github.com/bartekmp/osmosmjerka/pull/73),
  [`c0f79bf`](https://github.com/bartekmp/osmosmjerka/commit/c0f79bfeb260ebfeb3ccbf7af5b7ae84df251e15))

- Use staging environment, create a local mirror of the prod db when deploying to stage, switch from
  Argo to Flux ([#73](https://github.com/bartekmp/osmosmjerka/pull/73),
  [`c0f79bf`](https://github.com/bartekmp/osmosmjerka/commit/c0f79bfeb260ebfeb3ccbf7af5b7ae84df251e15))

### Feature

- Implement new way of adding a new row, remove EditRowForm entirely, polish animations, tone down
  day theme background ([#74](https://github.com/bartekmp/osmosmjerka/pull/74),
  [`1548eff`](https://github.com/bartekmp/osmosmjerka/commit/1548eff83bb90449b2387d2f5a732324cb63c94d))

- Improve the day light mode theme ([#74](https://github.com/bartekmp/osmosmjerka/pull/74),
  [`1548eff`](https://github.com/bartekmp/osmosmjerka/commit/1548eff83bb90449b2387d2f5a732324cb63c94d))


## v1.27.1 (2025-09-23)

### Enhancement

- Check the commit authorship to match semrel
  ([`688a809`](https://github.com/bartekmp/osmosmjerka/commit/688a80996f77d41056acdbb1bc998575c500c6db))

### Noissue

- Tolerate semantic release commits when validating
  ([`59464ab`](https://github.com/bartekmp/osmosmjerka/commit/59464ab5a1fa1067e277aa4e590709d5290d0097))


## v1.27.0 (2025-09-22)

### Bug Fixes

- Adapt ExportButton test
  ([`6933457`](https://github.com/bartekmp/osmosmjerka/commit/69334570bf568d75ee005b8cfa0366a35e592528))

- Remove failing mocks from test config
  ([`a8f6ea9`](https://github.com/bartekmp/osmosmjerka/commit/a8f6ea9d43fe61b45be685420a9c2627a17cef5a))

### Code Style

- Apply lint fixes to backend ([#70](https://github.com/bartekmp/osmosmjerka/pull/70),
  [`d173fe0`](https://github.com/bartekmp/osmosmjerka/commit/d173fe0279a3471252d1ca9a193629893ca31c45))

- Get rid of all linter warnings and errors ([#70](https://github.com/bartekmp/osmosmjerka/pull/70),
  [`d173fe0`](https://github.com/bartekmp/osmosmjerka/commit/d173fe0279a3471252d1ca9a193629893ca31c45))

- Reformat files ([#70](https://github.com/bartekmp/osmosmjerka/pull/70),
  [`d173fe0`](https://github.com/bartekmp/osmosmjerka/commit/d173fe0279a3471252d1ca9a193629893ca31c45))

### Continuous Integration

- Enforce branch/commit msg format, add new gh checks, reformat all files
  ([#70](https://github.com/bartekmp/osmosmjerka/pull/70),
  [`d173fe0`](https://github.com/bartekmp/osmosmjerka/commit/d173fe0279a3471252d1ca9a193629893ca31c45))

- Enforce using branch name prefix and commit message formats that are in line with semantic release
  definition from pyproject.toml ([#70](https://github.com/bartekmp/osmosmjerka/pull/70),
  [`d173fe0`](https://github.com/bartekmp/osmosmjerka/commit/d173fe0279a3471252d1ca9a193629893ca31c45))

- Fix the babel config file format ([#70](https://github.com/bartekmp/osmosmjerka/pull/70),
  [`d173fe0`](https://github.com/bartekmp/osmosmjerka/commit/d173fe0279a3471252d1ca9a193629893ca31c45))

- Modify frontend test cmdline ([#70](https://github.com/bartekmp/osmosmjerka/pull/70),
  [`d173fe0`](https://github.com/bartekmp/osmosmjerka/commit/d173fe0279a3471252d1ca9a193629893ca31c45))

- Reorg gh actions ([#70](https://github.com/bartekmp/osmosmjerka/pull/70),
  [`d173fe0`](https://github.com/bartekmp/osmosmjerka/commit/d173fe0279a3471252d1ca9a193629893ca31c45))

### Enhancement

- Upgrade frontend packages
  ([`eb19d33`](https://github.com/bartekmp/osmosmjerka/commit/eb19d330c711170d337d8087ed51c3f4fb35547a))

### Feature

- Separator detection convenience, update grid to muiv2
  ([#71](https://github.com/bartekmp/osmosmjerka/pull/71),
  [`dd87659`](https://github.com/bartekmp/osmosmjerka/commit/dd87659bc00a5c4fb016d45c791a90b80755de82))

- Show detected separator in the multiline input modal
  ([#71](https://github.com/bartekmp/osmosmjerka/pull/71),
  [`dd87659`](https://github.com/bartekmp/osmosmjerka/commit/dd87659bc00a5c4fb016d45c791a90b80755de82))

### Noissue

- Rename commit validation readme
  ([`a3f862a`](https://github.com/bartekmp/osmosmjerka/commit/a3f862ac7a935b00133cabcdca58bfca398b4ce0))

### Testing

- Remove test warnings ([#71](https://github.com/bartekmp/osmosmjerka/pull/71),
  [`dd87659`](https://github.com/bartekmp/osmosmjerka/commit/dd87659bc00a5c4fb016d45c791a90b80755de82))


## v1.26.0 (2025-09-22)

### Feature

- Add input lines dialog ([#69](https://github.com/bartekmp/osmosmjerka/pull/69),
  [`c1dbeae`](https://github.com/bartekmp/osmosmjerka/commit/c1dbeaefc9005a9571addcaf1380cedb433a1711))

- Add multiline input feature to upload phrases adhoc
  ([#69](https://github.com/bartekmp/osmosmjerka/pull/69),
  [`c1dbeae`](https://github.com/bartekmp/osmosmjerka/commit/c1dbeaefc9005a9571addcaf1380cedb433a1711))

- Multiline phrase upload dialog ([#69](https://github.com/bartekmp/osmosmjerka/pull/69),
  [`c1dbeae`](https://github.com/bartekmp/osmosmjerka/commit/c1dbeaefc9005a9571addcaf1380cedb433a1711))


## v1.25.2 (2025-09-01)

### Bug Fixes

- Ensure the exact count of phrases is placed on the grid respecting the difficulty level
  ([#67](https://github.com/bartekmp/osmosmjerka/pull/67),
  [`cf295b0`](https://github.com/bartekmp/osmosmjerka/commit/cf295b0237396aac7bea1ded8ca9cee08b4cb6f1))


## v1.25.1 (2025-08-29)

### Enhancement

- Update sqlalchemy dependency
  ([`d1ba975`](https://github.com/bartekmp/osmosmjerka/commit/d1ba975ef3ddfbd2ae1d9aa50b04a20fe2ebcffc))


## v1.25.0 (2025-08-18)

### Bug Fixes

- Invalidate cache when puzzle refresh is requested
  ([#66](https://github.com/bartekmp/osmosmjerka/pull/66),
  [`2bf048b`](https://github.com/bartekmp/osmosmjerka/commit/2bf048b8d271f172fa9eb5a6e40e880f11aac254))

### Enhancement

- Add unit tests, allow to override system settings per user, update readme
  ([#66](https://github.com/bartekmp/osmosmjerka/pull/66),
  [`2bf048b`](https://github.com/bartekmp/osmosmjerka/commit/2bf048b8d271f172fa9eb5a6e40e880f11aac254))

### Feature

- Add scoring system, create settings page, add progressive hinting system, fix dashboard loading
  ([#66](https://github.com/bartekmp/osmosmjerka/pull/66),
  [`2bf048b`](https://github.com/bartekmp/osmosmjerka/commit/2bf048b8d271f172fa9eb5a6e40e880f11aac254))

- Scoring system, new settings page ([#66](https://github.com/bartekmp/osmosmjerka/pull/66),
  [`2bf048b`](https://github.com/bartekmp/osmosmjerka/commit/2bf048b8d271f172fa9eb5a6e40e880f11aac254))


## v1.24.0 (2025-08-18)

### Bug Fixes

- Admin statistics ([#65](https://github.com/bartekmp/osmosmjerka/pull/65),
  [`f3197e3`](https://github.com/bartekmp/osmosmjerka/commit/f3197e34add6ba7387648a587fe2d23587ec1f83))

### Enhancement

- Add footer ([#65](https://github.com/bartekmp/osmosmjerka/pull/65),
  [`f3197e3`](https://github.com/bartekmp/osmosmjerka/commit/f3197e34add6ba7387648a587fe2d23587ec1f83))

### Feature

- Footer ([#65](https://github.com/bartekmp/osmosmjerka/pull/65),
  [`f3197e3`](https://github.com/bartekmp/osmosmjerka/commit/f3197e34add6ba7387648a587fe2d23587ec1f83))


## v1.23.4 (2025-08-17)

### Bug Fixes

- Statistics, remove logs
  ([`c0b5e58`](https://github.com/bartekmp/osmosmjerka/commit/c0b5e5893eadb567f482eb34dc26d94a3a619efa))


## v1.23.3 (2025-08-17)

### Bug Fixes

- Statistics gathering
  ([`7def933`](https://github.com/bartekmp/osmosmjerka/commit/7def933e2ff3768846b4f8168985ba66a3806008))


## v1.23.2 (2025-08-17)

### Bug Fixes

- Lacking language set id when editing, deleting or creating a new record
  ([`1ed483f`](https://github.com/bartekmp/osmosmjerka/commit/1ed483f63c4ae983913bbaeb071146f560f944a7))


## v1.23.1 (2025-08-17)

### Bug Fixes

- Default ignored categories for non-logged in users
  ([#64](https://github.com/bartekmp/osmosmjerka/pull/64),
  [`38fb200`](https://github.com/bartekmp/osmosmjerka/commit/38fb200b34574f3dc28b0752d1986e0921cd8a1d))

### Enhancement

- Add lacking translations ([#64](https://github.com/bartekmp/osmosmjerka/pull/64),
  [`38fb200`](https://github.com/bartekmp/osmosmjerka/commit/38fb200b34574f3dc28b0752d1986e0921cd8a1d))

- Browse records pagination buttons, additional translations, ignored categories query
  ([#64](https://github.com/bartekmp/osmosmjerka/pull/64),
  [`38fb200`](https://github.com/bartekmp/osmosmjerka/commit/38fb200b34574f3dc28b0752d1986e0921cd8a1d))

- Last and first page controls ([#64](https://github.com/bartekmp/osmosmjerka/pull/64),
  [`38fb200`](https://github.com/bartekmp/osmosmjerka/commit/38fb200b34574f3dc28b0752d1986e0921cd8a1d))


## v1.23.0 (2025-08-16)

### Bug Fixes

- Phrases uploading ([#63](https://github.com/bartekmp/osmosmjerka/pull/63),
  [`cd78a61`](https://github.com/bartekmp/osmosmjerka/commit/cd78a615fa16d896ed77d72bb115b11f1e300191))

- Resolve problems with caching in unit tests
  ([#63](https://github.com/bartekmp/osmosmjerka/pull/63),
  [`cd78a61`](https://github.com/bartekmp/osmosmjerka/commit/cd78a615fa16d896ed77d72bb115b11f1e300191))

### Feature

- Duplicates management dashboard ([#63](https://github.com/bartekmp/osmosmjerka/pull/63),
  [`cd78a61`](https://github.com/bartekmp/osmosmjerka/commit/cd78a615fa16d896ed77d72bb115b11f1e300191))

- Rate limiting for certain API calls, caching for constant data
  ([#63](https://github.com/bartekmp/osmosmjerka/pull/63),
  [`cd78a61`](https://github.com/bartekmp/osmosmjerka/commit/cd78a615fa16d896ed77d72bb115b11f1e300191))


## v1.22.0 (2025-08-15)

### Bug Fixes

- Disallow role changing for root admin ([#62](https://github.com/bartekmp/osmosmjerka/pull/62),
  [`da912cd`](https://github.com/bartekmp/osmosmjerka/commit/da912cd8ce232ddd5ca69c5b384ccf747cabd8f6))

### Feature

- Game stats ([#62](https://github.com/bartekmp/osmosmjerka/pull/62),
  [`da912cd`](https://github.com/bartekmp/osmosmjerka/commit/da912cd8ce232ddd5ca69c5b384ccf747cabd8f6))

- Player statistics, detailed stats panel for admins, player stats breakdown in profile view
  ([#62](https://github.com/bartekmp/osmosmjerka/pull/62),
  [`da912cd`](https://github.com/bartekmp/osmosmjerka/commit/da912cd8ce232ddd5ca69c5b384ccf747cabd8f6))


## v1.21.0 (2025-08-14)

### Enhancement

- Reduce api calls, reorganize backend code ([#61](https://github.com/bartekmp/osmosmjerka/pull/61),
  [`4ff0a8f`](https://github.com/bartekmp/osmosmjerka/commit/4ff0a8f12eea59611e4ac70d0a6479236c5079a8))

- Reduce the number of API requests for admin login
  ([#61](https://github.com/bartekmp/osmosmjerka/pull/61),
  [`4ff0a8f`](https://github.com/bartekmp/osmosmjerka/commit/4ff0a8f12eea59611e4ac70d0a6479236c5079a8))

- Update readme with recent admin panel changes and language sets description
  ([#61](https://github.com/bartekmp/osmosmjerka/pull/61),
  [`4ff0a8f`](https://github.com/bartekmp/osmosmjerka/commit/4ff0a8f12eea59611e4ac70d0a6479236c5079a8))

### Feature

- Batch operations in admin panel ([#61](https://github.com/bartekmp/osmosmjerka/pull/61),
  [`4ff0a8f`](https://github.com/bartekmp/osmosmjerka/commit/4ff0a8f12eea59611e4ac70d0a6479236c5079a8))

- Batch operations, reducing API calls number, updating README
  ([#61](https://github.com/bartekmp/osmosmjerka/pull/61),
  [`4ff0a8f`](https://github.com/bartekmp/osmosmjerka/commit/4ff0a8f12eea59611e4ac70d0a6479236c5079a8))


## v1.20.1 (2025-08-13)

### Bug Fixes

- Add lodash to frontend deps
  ([`bfac815`](https://github.com/bartekmp/osmosmjerka/commit/bfac81583eed6ae8341bc72d94a81ea922692f0e))

### Enhancement

- Change labels in language set dropdown
  ([`a339db2`](https://github.com/bartekmp/osmosmjerka/commit/a339db2d2f1fbf4e4c378437f9015621ca369467))


## v1.20.0 (2025-08-13)

### Bug Fixes

- Remove IGNORED_CATEGORIES env var ([#60](https://github.com/bartekmp/osmosmjerka/pull/60),
  [`ad6d029`](https://github.com/bartekmp/osmosmjerka/commit/ad6d029392faed0b9162eb0a3a9a3bad3231bf4f))

### Enhancement

- Remove unused files, reformat sources ([#60](https://github.com/bartekmp/osmosmjerka/pull/60),
  [`ad6d029`](https://github.com/bartekmp/osmosmjerka/commit/ad6d029392faed0b9162eb0a3a9a3bad3231bf4f))

### Feature

- Flexible categories ignoring, default ignored categories for each language set, rich UI for set
  configuration ([#60](https://github.com/bartekmp/osmosmjerka/pull/60),
  [`ad6d029`](https://github.com/bartekmp/osmosmjerka/commit/ad6d029392faed0b9162eb0a3a9a3bad3231bf4f))

- Ignored categories ([#60](https://github.com/bartekmp/osmosmjerka/pull/60),
  [`ad6d029`](https://github.com/bartekmp/osmosmjerka/commit/ad6d029392faed0b9162eb0a3a9a3bad3231bf4f))

- Ignored categories setting ([#60](https://github.com/bartekmp/osmosmjerka/pull/60),
  [`ad6d029`](https://github.com/bartekmp/osmosmjerka/commit/ad6d029392faed0b9162eb0a3a9a3bad3231bf4f))


## v1.19.0 (2025-08-08)

### Bug Fixes

- Language set upload ([#59](https://github.com/bartekmp/osmosmjerka/pull/59),
  [`de3d71f`](https://github.com/bartekmp/osmosmjerka/commit/de3d71fded47ac90e599c1bbe2b1b748b82cf862))

### Enhancement

- Display loading overlay when creating language set
  ([#59](https://github.com/bartekmp/osmosmjerka/pull/59),
  [`de3d71f`](https://github.com/bartekmp/osmosmjerka/commit/de3d71fded47ac90e599c1bbe2b1b748b82cf862))

### Feature

- Uploading language sets ([#59](https://github.com/bartekmp/osmosmjerka/pull/59),
  [`de3d71f`](https://github.com/bartekmp/osmosmjerka/commit/de3d71fded47ac90e599c1bbe2b1b748b82cf862))

- Uploading new language sets, making sets default for all
  ([#59](https://github.com/bartekmp/osmosmjerka/pull/59),
  [`de3d71f`](https://github.com/bartekmp/osmosmjerka/commit/de3d71fded47ac90e599c1bbe2b1b748b82cf862))


## v1.18.0 (2025-08-08)

### Feature

- Deduplicate UI components, unify layout ([#58](https://github.com/bartekmp/osmosmjerka/pull/58),
  [`5a0f5e9`](https://github.com/bartekmp/osmosmjerka/commit/5a0f5e9ad228133f2a36fb36aa2f3e6cf0e9d15f))


## v1.17.3 (2025-08-08)

### Bug Fixes

- Frontend versioning
  ([`c2d35db`](https://github.com/bartekmp/osmosmjerka/commit/c2d35dbfd4d1cc6a77a4bfa25a33f2ec4dcefd28))


## v1.17.2 (2025-08-07)

### Bug Fixes

- Wrong endpoint used for language set management
  ([`1985e1e`](https://github.com/bartekmp/osmosmjerka/commit/1985e1e908c2b957784442110ee2c962af02959f))


## v1.17.1 (2025-08-07)

### Bug Fixes

- Remove WordList files
  ([`401bf47`](https://github.com/bartekmp/osmosmjerka/commit/401bf47d713a2d8602de9a0d455e012a7f5245b7))

### Enhancement

- Deduplicate frontend components, update readmes, tweak frontend build vars
  ([#57](https://github.com/bartekmp/osmosmjerka/pull/57),
  [`a0eb9ea`](https://github.com/bartekmp/osmosmjerka/commit/a0eb9eac8523fcac8366423333ac9537226e81e9))

- Deduplicate GameHeader and AllFoundMessage, improve language and layout
  ([#57](https://github.com/bartekmp/osmosmjerka/pull/57),
  [`a0eb9ea`](https://github.com/bartekmp/osmosmjerka/commit/a0eb9eac8523fcac8366423333ac9537226e81e9))

- Update readmes, adapt frontend build env vars
  ([#57](https://github.com/bartekmp/osmosmjerka/pull/57),
  [`a0eb9ea`](https://github.com/bartekmp/osmosmjerka/commit/a0eb9eac8523fcac8366423333ac9537226e81e9))


## v1.17.0 (2025-08-07)

### Feature

- Add general error screen, fix static path mount, use dev/prod variable in build, add dev readme
  ([#56](https://github.com/bartekmp/osmosmjerka/pull/56),
  [`c3b92ee`](https://github.com/bartekmp/osmosmjerka/commit/c3b92eeb79ff3ab66d46446c302b6ba99645f401))

- Allow creating more than 1 language set, refactor 'word' to 'phrase', add new admin dashboards and
  controls to work with language sets ([#56](https://github.com/bartekmp/osmosmjerka/pull/56),
  [`c3b92ee`](https://github.com/bartekmp/osmosmjerka/commit/c3b92eeb79ff3ab66d46446c302b6ba99645f401))


## v1.16.1 (2025-08-06)

### Bug Fixes

- Mexican wave success animation not working
  ([`a3bc168`](https://github.com/bartekmp/osmosmjerka/commit/a3bc16880a65c5aaba25268cfbc7b834c451e920))


## v1.16.0 (2025-08-06)

### Enhancement

- Reduce the complexity of movement events ([#55](https://github.com/bartekmp/osmosmjerka/pull/55),
  [`f820d18`](https://github.com/bartekmp/osmosmjerka/commit/f820d18e5bb5c89dc10afc20d11d1567801ac9b4))

### Feature

- Improved mouse cursor movement recognition, reorganized GridCell code
  ([#55](https://github.com/bartekmp/osmosmjerka/pull/55),
  [`f820d18`](https://github.com/bartekmp/osmosmjerka/commit/f820d18e5bb5c89dc10afc20d11d1567801ac9b4))

- Reorganize grid cell selection logic, improve accuracy
  ([#55](https://github.com/bartekmp/osmosmjerka/pull/55),
  [`f820d18`](https://github.com/bartekmp/osmosmjerka/commit/f820d18e5bb5c89dc10afc20d11d1567801ac9b4))


## v1.15.0 (2025-08-06)

### Feature

- Improve grid generation algorithm, change standard grid sized, display ignored categories, tweak
  locale ([#54](https://github.com/bartekmp/osmosmjerka/pull/54),
  [`2dda521`](https://github.com/bartekmp/osmosmjerka/commit/2dda52133bfff344fa4f47e7f5118aa77f382c88))


## v1.14.1 (2025-08-05)

### Enhancement

- Refactor backend, add unit tests ([#53](https://github.com/bartekmp/osmosmjerka/pull/53),
  [`f2c1e9d`](https://github.com/bartekmp/osmosmjerka/commit/f2c1e9d049b69f1e5b8ae68da3b3bc8b2959b802))


## v1.14.0 (2025-08-05)

### Feature

- Add tag-like category editing, with autocompletion and suggestions
  ([#52](https://github.com/bartekmp/osmosmjerka/pull/52),
  [`40757b4`](https://github.com/bartekmp/osmosmjerka/commit/40757b4a545bffb0761c1f54dda1e7057b5e26c5))


## v1.13.1 (2025-08-04)

### Enhancement

- Add a helper text to edit row modal ([#51](https://github.com/bartekmp/osmosmjerka/pull/51),
  [`dd8bc1d`](https://github.com/bartekmp/osmosmjerka/commit/dd8bc1d45910c4aff73f5973a9e9925dde6166eb))


## v1.13.0 (2025-08-04)

### Feature

- Enrich admin words table with new modal, scrolls, validation, add unit tests
  ([#50](https://github.com/bartekmp/osmosmjerka/pull/50),
  [`96a2edd`](https://github.com/bartekmp/osmosmjerka/commit/96a2eddfececdbc517f5d104e27de82d70aa046a))


## v1.12.0 (2025-08-04)

### Feature

- Improved table generation in admin panel, dev env startup script, duplicate files removal
  ([#49](https://github.com/bartekmp/osmosmjerka/pull/49),
  [`beeb63d`](https://github.com/bartekmp/osmosmjerka/commit/beeb63d72912d13f3aa60ac3e5abd14c6f670ce1))


## v1.11.1 (2025-08-01)

### Enhancement

- Reorganize file structure ([#48](https://github.com/bartekmp/osmosmjerka/pull/48),
  [`bfad2bd`](https://github.com/bartekmp/osmosmjerka/commit/bfad2bd5b1f3ba6ae7a0f3d08a494e0755a6bdd6))


## v1.11.0 (2025-08-01)

### Enhancement

- Reorganize files, split big files ([#47](https://github.com/bartekmp/osmosmjerka/pull/47),
  [`d71192a`](https://github.com/bartekmp/osmosmjerka/commit/d71192a0879cb19ba5d66ab4e1cc35a12442f089))

### Feature

- Add celebration effects ([#47](https://github.com/bartekmp/osmosmjerka/pull/47),
  [`d71192a`](https://github.com/bartekmp/osmosmjerka/commit/d71192a0879cb19ba5d66ab4e1cc35a12442f089))

- Celebration effects ([#47](https://github.com/bartekmp/osmosmjerka/pull/47),
  [`d71192a`](https://github.com/bartekmp/osmosmjerka/commit/d71192a0879cb19ba5d66ab4e1cc35a12442f089))


## v1.10.0 (2025-08-01)

### Feature

- Add resizable columns, add search box for words table
  ([#46](https://github.com/bartekmp/osmosmjerka/pull/46),
  [`69cced4`](https://github.com/bartekmp/osmosmjerka/commit/69cced42f51cb92543fbb70b1ae600fa6bd00c2c))


## v1.9.3 (2025-07-31)

### Enhancement

- Improved layout details, removed PDF export, reformatted frontend code
  ([#45](https://github.com/bartekmp/osmosmjerka/pull/45),
  [`9b7f07f`](https://github.com/bartekmp/osmosmjerka/commit/9b7f07f15809982f1704f7b9615f58e62573b6b9))


## v1.9.2 (2025-07-31)

### Enhancement

- Introduce lazy loading of frontend modules, improve error messages when not enough words to
  generate a puzzle ([#44](https://github.com/bartekmp/osmosmjerka/pull/44),
  [`6a7dde6`](https://github.com/bartekmp/osmosmjerka/commit/6a7dde605ea4691577ced5a1db1ea741fda34ee3))


## v1.9.1 (2025-07-30)

### Bug Fixes

- Order rows by id when fetching from db
  ([`3a3000a`](https://github.com/bartekmp/osmosmjerka/commit/3a3000a3a9aee898727d421aa6c3c50aa3aec1d1))


## v1.9.0 (2025-07-30)

### Feature

- Implement language switch, add i18n files for en, hr and pl
  ([#43](https://github.com/bartekmp/osmosmjerka/pull/43),
  [`d3fd312`](https://github.com/bartekmp/osmosmjerka/commit/d3fd3122ec42bb4191239b743d221002212e8382))


## v1.8.2 (2025-07-29)

### Bug Fixes

- Wrong font path
  ([`c20268e`](https://github.com/bartekmp/osmosmjerka/commit/c20268ee76292d9169eb99687650d014e0e28d52))


## v1.8.1 (2025-07-29)

### Bug Fixes

- Frontend semantic version, reformat code, minor fixes
  ([#42](https://github.com/bartekmp/osmosmjerka/pull/42),
  [`ca5ca35`](https://github.com/bartekmp/osmosmjerka/commit/ca5ca350f7cc21b1ab6e92a9c5a2e98cb353e2be))

- Missing escape character in jenkinsfile
  ([`db69595`](https://github.com/bartekmp/osmosmjerka/commit/db69595fba19ff5abd1cbf91398c6fe4869bb558))


## v1.8.0 (2025-07-29)

### Feature

- Root user handling improvements and night mode button uniform placement
  ([#41](https://github.com/bartekmp/osmosmjerka/pull/41),
  [`90e4942`](https://github.com/bartekmp/osmosmjerka/commit/90e49422f4d4e90f2dd0f490664459f418dd7b1c))


## v1.7.3 (2025-07-29)

### Bug Fixes

- Root admin account verification
  ([`21686cb`](https://github.com/bartekmp/osmosmjerka/commit/21686cb0032deb2c1fcd935cb753aee38eca15fc))


## v1.7.2 (2025-07-29)

### Bug Fixes

- Ensure the root admin account exists ([#40](https://github.com/bartekmp/osmosmjerka/pull/40),
  [`7d2a9ad`](https://github.com/bartekmp/osmosmjerka/commit/7d2a9ad7014e2cdb3f934ec1cbd3325009b0ce7c))


## v1.7.1 (2025-07-29)

### Enhancement

- Create db manager for easier maintenance, use github actions to run unit tests
  ([#39](https://github.com/bartekmp/osmosmjerka/pull/39),
  [`13b8596`](https://github.com/bartekmp/osmosmjerka/commit/13b85968667b40b7066c1dbaf8efaa84d9449925))


## v1.7.0 (2025-07-28)

### Feature

- Add user profile management and login ([#38](https://github.com/bartekmp/osmosmjerka/pull/38),
  [`de84f25`](https://github.com/bartekmp/osmosmjerka/commit/de84f25483e8d5fb53da46a9132a60d5e8a99d61))


## v1.6.2 (2025-07-28)

### Bug Fixes

- Words normalization is now performed in the right place
  ([#37](https://github.com/bartekmp/osmosmjerka/pull/37),
  [`898770e`](https://github.com/bartekmp/osmosmjerka/commit/898770e86756a38d74f2c988ad86fe8319c037a1))


## v1.6.1 (2025-07-28)

### Bug Fixes

- Normalize words before generating grids ([#36](https://github.com/bartekmp/osmosmjerka/pull/36),
  [`0f53abb`](https://github.com/bartekmp/osmosmjerka/commit/0f53abbbb5b0ad6d42a4d9f4c1f492135a858f19))


## v1.6.0 (2025-07-28)

### Feature

- Display progress circles for uploading and clearing database, improve file upload performance,
  resolve minor issues with category filtering and index reset
  ([#35](https://github.com/bartekmp/osmosmjerka/pull/35),
  [`447e027`](https://github.com/bartekmp/osmosmjerka/commit/447e0277f7b19f51b93b58b5b0956e85f4718b7c))


## v1.5.2 (2025-07-28)

### Enhancement

- Add unit tests for pdf and png exports
  ([`b938018`](https://github.com/bartekmp/osmosmjerka/commit/b9380186db65db08c8c3b4cc919c63772ad218c8))


## v1.5.1 (2025-07-28)

### Enhancement

- Freeze requirements
  ([`9dd3ca1`](https://github.com/bartekmp/osmosmjerka/commit/9dd3ca12d16cad4d6d2d0a578bac613b0e9955af))


## v1.5.0 (2025-07-28)

### Feature

- Move to postgresql, add new export formats - pdf and png
  ([#34](https://github.com/bartekmp/osmosmjerka/pull/34),
  [`888912c`](https://github.com/bartekmp/osmosmjerka/commit/888912c823c956b16b2942f62f8ad5c9c9acc9d2))


## v1.4.1 (2025-07-26)

### Bug Fixes

- Grid rightmost column overflow on mobile ([#32](https://github.com/bartekmp/osmosmjerka/pull/32),
  [`b60842e`](https://github.com/bartekmp/osmosmjerka/commit/b60842e30aa1fdea4a97ded60801dce5bff72adc))

- Night mode button position in various display modes
  ([#32](https://github.com/bartekmp/osmosmjerka/pull/32),
  [`b60842e`](https://github.com/bartekmp/osmosmjerka/commit/b60842e30aa1fdea4a97ded60801dce5bff72adc))


## v1.4.0 (2025-07-25)

### Feature

- Add day/night toggle switch, create night mode style
  ([#31](https://github.com/bartekmp/osmosmjerka/pull/31),
  [`a57f56e`](https://github.com/bartekmp/osmosmjerka/commit/a57f56eabe1f615aceead46b3346b26bba999a70))

- Logo changing colors easter egg ([#31](https://github.com/bartekmp/osmosmjerka/pull/31),
  [`a57f56e`](https://github.com/bartekmp/osmosmjerka/commit/a57f56eabe1f615aceead46b3346b26bba999a70))


## v1.3.0 (2025-07-25)

### Bug Fixes

- Pull the entire repo for semantic releasing
  ([`756fbf0`](https://github.com/bartekmp/osmosmjerka/commit/756fbf0b124c958a8ce93ee91edb75e8ee89f7d7))

### Feature

- Add a button to collapse the controls on mobile screen
  ([#30](https://github.com/bartekmp/osmosmjerka/pull/30),
  [`8636d25`](https://github.com/bartekmp/osmosmjerka/commit/8636d2512a54fa88456585209b78c355190dbd0c))

- Optimize layout on small displays ([#30](https://github.com/bartekmp/osmosmjerka/pull/30),
  [`8636d25`](https://github.com/bartekmp/osmosmjerka/commit/8636d2512a54fa88456585209b78c355190dbd0c))


## v1.2.0 (2025-07-25)

### Feature

- Change the buttons to emoji-only on narrow displays
  ([#29](https://github.com/bartekmp/osmosmjerka/pull/29),
  [`f9ccd63`](https://github.com/bartekmp/osmosmjerka/commit/f9ccd6302ea8ff9dafd0dfa74988f436ac5a9ed4))

- Make the layout more readable on smaller screens
  ([#29](https://github.com/bartekmp/osmosmjerka/pull/29),
  [`f9ccd63`](https://github.com/bartekmp/osmosmjerka/commit/f9ccd6302ea8ff9dafd0dfa74988f436ac5a9ed4))


## v1.1.3 (2025-07-24)

### Bug Fixes

- Restore touch controls on mobile after introducing MUI
  ([#28](https://github.com/bartekmp/osmosmjerka/pull/28),
  [`30080a6`](https://github.com/bartekmp/osmosmjerka/commit/30080a603d96bca319c74beb9cb01eef2811e525))


## v1.1.2 (2025-07-24)

### Bug Fixes

- Remove leftover emoji from translation button
  ([`82681fd`](https://github.com/bartekmp/osmosmjerka/commit/82681fd7061aa2ea32430ffd301365a39a64924f))


## v1.1.1 (2025-07-24)

### Bug Fixes

- Wrong DB file path
  ([`e1f19af`](https://github.com/bartekmp/osmosmjerka/commit/e1f19af96e79a347c0823be983b2e0f01deb00d8))


## v1.1.0 (2025-07-24)

### Feature

- Allow editing rows inline in the admin panel page
  ([#27](https://github.com/bartekmp/osmosmjerka/pull/27),
  [`1554bcc`](https://github.com/bartekmp/osmosmjerka/commit/1554bccfd013b153a2e48d9359abbab8c613df83))

- Use Material UI framework instead of raw CSS styling, use themes
  ([#27](https://github.com/bartekmp/osmosmjerka/pull/27),
  [`1554bcc`](https://github.com/bartekmp/osmosmjerka/commit/1554bccfd013b153a2e48d9359abbab8c613df83))


## v1.0.6 (2025-07-22)

### Bug Fixes

- Dockerfile paths
  ([`bc820fc`](https://github.com/bartekmp/osmosmjerka/commit/bc820fc7b49498d27e302877dd8b419fd3882c51))


## v1.0.5 (2025-07-22)

### Bug Fixes

- Remove default variable value from Jenkinsfile
  ([`832157f`](https://github.com/bartekmp/osmosmjerka/commit/832157f1c0529d56ebce7f080238589d619e8d57))


## v1.0.4 (2025-07-22)

### Bug Fixes

- Image push skip
  ([`a06f21a`](https://github.com/bartekmp/osmosmjerka/commit/a06f21a21c79c5f521bc899ab86e5b000eafb13a))


## v1.0.3 (2025-07-22)

### Bug Fixes

- Invalid conditional in jenkinsfile
  ([`bf9cadc`](https://github.com/bartekmp/osmosmjerka/commit/bf9cadc907115a3948cd2b7bef015d325d3c99e7))


## v1.0.2 (2025-07-22)

### Bug Fixes

- Jenkinsfile inverted logic
  ([`bd52acd`](https://github.com/bartekmp/osmosmjerka/commit/bd52acd3c92fe2cc87aced3825b624fdf6fe9999))


## v1.0.1 (2025-07-22)

### Bug Fixes

- Refactor dockerfile
  ([`7ca3b03`](https://github.com/bartekmp/osmosmjerka/commit/7ca3b032bd7401d09700b2aea2016d4413802886))

- Reset versioning
  ([`a540b5d`](https://github.com/bartekmp/osmosmjerka/commit/a540b5d975eb1f90632b3efceebc2220797da783))

- Trigger image build
  ([`510f97f`](https://github.com/bartekmp/osmosmjerka/commit/510f97f23cc09256b16ea636ee8feaa3b8ee9bdf))

- Wrong jenkinsfile gitops variable
  ([`2520f0e`](https://github.com/bartekmp/osmosmjerka/commit/2520f0eb4af5cecc0f1200553e3871ff447d979e))


## v1.0.0 (2025-07-22)

- Initial Release
