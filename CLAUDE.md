# CLAUDE.md

A Django app published on PyPI as `django-istat-italian-places`: the regions, provinces and municipalities of Italy as models, with the admin and a read-only API (Django REST Framework). The Python module is `comuni_italiani`.

## Commands

```sh
pip install -e . -r requirements-dev.txt
pytest                             # on SQLite in memory, without the network
pytest -m istat                    # downloads the real ISTAT file and imports it twice
ruff check . && ruff format .
DJANGO_SETTINGS_MODULE=comuni_italiani.tests.settings django-admin makemigrations comuni_italiani
```

## What must not break

Other projects have foreign keys to these tables and call this API.

- **Primary keys.** An import updates the rows and keeps their `pk`, also when ISTAT changes the code of a comune or of a province. It never deletes a place that no longer exists, because the records of a project can point to it.
- **All or nothing.** The import is one transaction, and `get_comuni_italiani` checks the columns before it. A file that is not as expected stops the command with an error.
- **Names.** Models, fields, URLs, query parameters and JSON keys are public, as they are: English fields on Italian models, `cities` for the comuni of a province. Renaming one is a breaking change, for the release notes.
- **Migrations.** Add new ones, and leave the published ones unchanged.
- **Versions.** The code runs on every Python and Django of the matrix in `tests.yml`. The same versions are in `requires-python`, `dependencies` and `classifiers` of `pyproject.toml`: change them together.

## The ISTAT file

- `utils/italian_localization.py` downloads the `.xlsx`. ISTAT has not updated its CSV since January 2024.
- The columns are found by their exact Italian name, with its line breaks and spaces. ISTAT renames them without notice: `istat-file.yml` tries the import every Monday. When it fails, use the `istat-file` skill. GitHub turns off the workflows with a schedule after 60 days without commits: if `gh workflow list -a` shows `disabled_inactivity`, tell Francesco.
- Every value becomes text: codes keep their zeros, and `NA` is the sign of Napoli.
- `denomination` is not unique: there are two comuni called Livo. `code` is.

## API

- The order always ends with the primary key, or pagination can repeat a comune or skip it.
- The filters come from the settings of the project: `tests/settings.py` has the same ones as the README.
- Each list makes a fixed number of queries. A new nested field needs its `select_related` or `prefetch_related`.
- The docstrings of the views and the `help_text` of the filters are public: the OpenAPI schema shows them. Notes on the code are comments. Each shape of the JSON has its own serializer class, or the schema gives two types the same name.

## Documentation

`docs/` is built by [Zensical](https://zensical.org/docs/) and published on GitHub Pages by `docs.yml`, when it changes on `main`. A change to a model, a filter or the import changes its page in the same PR. Run the examples before you write their result.

```sh
pip install -r requirements-docs.txt
zensical serve
zensical build --clean --strict    # stops on a broken link, as in CI
```

The README is also the page on PyPI: keep there the quick start, and the rest in `docs/`.

## Related repositories

- [`django-istat-deploy`](https://github.com/FraCata00/django-istat-deploy) runs the public API linked in the README. It has the data of the day its image was built.
- The [page of the package](https://francescocataldo.dev/work/italian-places/) is in `fracata00.github.io`, with a map drawn from the public API.

## Git

Branch from `main` and open a PR. Commits are one line in English, Conventional Commits style. Pin GitHub Actions to a commit SHA, with the version in a comment. To publish a version, use the `release` skill.
