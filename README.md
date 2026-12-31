# django-istat-italian-places

[![Version on PyPI](https://img.shields.io/pypi/v/django-istat-italian-places)](https://pypi.org/project/django-istat-italian-places/)
[![Tests](https://img.shields.io/github/actions/workflow/status/FraCata00/django-istat-italian-places/tests.yml?branch=main&label=tests)](https://github.com/FraCata00/django-istat-italian-places/actions/workflows/tests.yml)
[![License](https://img.shields.io/github/license/FraCata00/django-istat-italian-places)](https://github.com/FraCata00/django-istat-italian-places/blob/main/LICENSE)
[![CodeQL](https://github.com/FraCata00/django-istat-italian-places/workflows/CodeQL/badge.svg)](https://github.com/FraCata00/django-istat-italian-places/actions?query=workflow%3ACodeQL)
[![Ask DeepWiki](https://deepwiki.com/badge.svg)](https://deepwiki.com/FraCata00/django-istat-italian-places)

The regions, provinces and municipalities of Italy as Django models, with the admin and a read-only API. One command imports them from the [official ISTAT list](https://www.istat.it/classificazione/codici-dei-comuni-delle-province-e-delle-regioni/) and updates them.

[Try the public API](https://djangoistat.koyeb.app/comuni_italiani/comuni/?search=roma): it answers after a few seconds if nobody has used it for a while.

## Quick start

It needs Python 3.10 or later and Django 4.2 or later.

1. Install the package:

   ```sh
   pip install django-istat-italian-places
   ```

2. Add the apps and the API filters to your settings:

   ```python
   INSTALLED_APPS = [
       # ...
       "rest_framework",
       "django_filters",
       "comuni_italiani",
   ]

   REST_FRAMEWORK = {
       "DEFAULT_FILTER_BACKENDS": [
           "django_filters.rest_framework.DjangoFilterBackend",
           "rest_framework.filters.SearchFilter",
       ],
   }
   ```

   Without the filters, the API ignores `?search=` and the other parameters. It uses the permissions and the pagination of your project.

3. Add the API to your `urls.py`. Skip this step if you only need the models:

   ```python
   path("comuni_italiani/", include("comuni_italiani.urls")),
   ```

4. Create the tables and import the data:

   ```sh
   python manage.py migrate
   python manage.py import_istat_data
   ```

   The command asks for confirmation: `--force` skips the question.

## Use it

```python
from comuni_italiani.models import Comune

roma = Comune.objects.get(code="058091")
roma.province.auto_code            # "RM"
roma.province.region.denomination  # "Lazio"
```

Run `import_istat_data` again to update the data. The rows keep their primary key, also when ISTAT changes the code of a municipality, and no place is deleted: your foreign keys stay valid.

## Documentation

- [Models](https://francescocataldo.dev/django-istat-italian-places/models/): the fields, and how to link your own models
- [Updating the data](https://francescocataldo.dev/django-istat-italian-places/updating/): what changes, and what to check
- [API](https://francescocataldo.dev/django-istat-italian-places/api/): the addresses and the parameters

## Development

See [CONTRIBUTING.md](https://github.com/FraCata00/django-istat-italian-places/blob/main/CONTRIBUTING.md).

## License

BSD 2-Clause: see the [LICENSE](https://github.com/FraCata00/django-istat-italian-places/blob/main/LICENSE) file.
