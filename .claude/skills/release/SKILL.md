---
name: release
description: Publish a new version of the package on PyPI, or write its release notes.
---

A version on PyPI cannot be replaced: publish it only after Francesco has approved the number and the notes.

## 1. Choose the number

List every commit since the last tag: `git log $(git describe --tags --abbrev=0)..origin/main --no-merges`.

The versions are `0.x`. Increase the second number if a project has to do something, or if the imported data, the API or the supported versions change. Otherwise increase the third.

## 2. Check

- The last run of `tests.yml` on `main` passed.
- `pytest -m istat` passes now, on your computer.
- If the import or the models changed, install the last version from PyPI in a new environment, import the data, install the new code, migrate and import again. Every `pk` must still belong to the same place.

## 3. Write the notes

Use the shape of [v0.5.0](https://github.com/FraCata00/django-istat-italian-places/releases/tag/v0.5.0): a paragraph on the main change, "What changes", "How to update". Say what a project must check by hand, with names of real places. Leave out changes that only concern this repository. The releases are the changelog: there is no other file.

Show Francesco the number and the notes, and wait for a yes.

## 4. Publish

1. Change `version` in `pyproject.toml` in a PR called `chore: release X.Y.Z`, and wait until it is merged.
2. `gh release create vX.Y.Z --target main --title vX.Y.Z --notes-file <file>`. This starts `python-publish.yml`, which stops if the tag and the version differ.
3. Wait for the workflow, then install the version from PyPI in a new environment.

The release is done when that installation works.

## 5. After

If the data or the API changed, tell Francesco that the public API needs a new build of `django-istat-deploy` without the cache, and then the map of the portfolio needs `scripts/comuni.py`.
