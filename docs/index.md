# Quick start

`django-istat-italian-places` adds the regions, provinces and municipalities of Italy to a Django project: three models, their admin and a read-only API. One command imports them from the [official ISTAT list](https://www.istat.it/classificazione/codici-dei-comuni-delle-province-e-delle-regioni/).

It needs Python 3.10 or later and Django 4.2 or later.

## Install

```sh
pip install django-istat-italian-places
```

Add the app to your settings. The other two are for the API:

```python title="settings.py"
INSTALLED_APPS = [
    # ...
    "rest_framework",
    "django_filters",
    "comuni_italiani",
]
```

## Import the data

```sh
python manage.py migrate
python manage.py import_istat_data
```

The command asks for confirmation. In a script, use `--force`:

```sh
python manage.py import_istat_data --force
```

It needs the network, takes a few seconds and prints what it has imported:

```text
Regioni: 20
Province: 110
Comuni creati: 7894, aggiornati: 0
```

## Use it

```python
from comuni_italiani.models import Comune

roma = Comune.objects.get(code="058091")
roma.province.auto_code  # "RM"
roma.province.region.denomination  # "Lazio"
```

Next, [link your models to a place](models.md#link-your-models), or [add the API](api.md#add-it-to-your-project).
