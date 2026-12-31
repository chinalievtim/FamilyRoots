# Contributing to FamilyRoots

Ideas, translation fixes and bug reports are welcome. Use fictional examples only. Do not submit actual names, family archives, photos, birth dates, backups, contact details or other sensitive information; never use other people's records without permission.

1. Fork the repository and work on a branch.
2. Keep the application local-first, dependency-light, and network-free unless a proposed feature explicitly changes that design and is reviewed for privacy.
3. Run the existing smoke test using an isolated browser and synthetic input: install Playwright separately (`pip install playwright`; `playwright install chromium`), then `python test_app.py`. If using an installed Chromium-family browser, set `CHROMIUM_PATH` to its executable. Inspect desktop and narrow-screen layouts. Do not use real archives for testing.
4. Open a pull request describing the change, rationale, test coverage, and any privacy implications. Do not introduce tracking, implicit uploads, identity inference from photos, or unconsented sharing.

Current releases are early prototypes; behavior and data formats may evolve. Contributions to the project are made under the MIT license.
