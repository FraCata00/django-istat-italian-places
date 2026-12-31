# Updating the data

ISTAT updates its list when municipalities merge or provinces change. To get the changes, run the import again:

```sh
python manage.py import_istat_data --force
```

Everything happens in one transaction. If something goes wrong, the database stays as it was.

## What happens to each place

| In the new file | In your database |
|---|---|
| The same code | The row is updated |
| A new code for the same municipality | The row is updated and keeps its primary key |
| A new code for a province with the same name and region | The row is updated and keeps its primary key |
| A new place | A new row |
| A place that is no longer there | Nothing: the row stays, because your records can point to it |

## After an update

Read the [release notes](https://github.com/FraCata00/django-istat-italian-places/releases): they name the places to check when a change is large.

A province that no longer exists stays without municipalities. This finds them:

```python
from comuni_italiani.models import Provincia

Provincia.objects.filter(cities=None)
```

If your records point to one of them, move them to the new province.

!!! note "Codes saved elsewhere"

    If you keep ISTAT codes outside these tables, they do not follow the changes. In 2026 the codes of all the municipalities of Sardinia changed.

## When ISTAT changes the file

ISTAT can rename the columns of the file without notice. The command then stops, and says which ones are missing:

```text
CommandError: Nothing was imported: the ISTAT file has changed, these columns are missing: [...]
```

Your data stays as it was. Look for a new version of the package:

```sh
pip install -U django-istat-italian-places
```

This repository tries the import every week. If there is no new version yet, [open an issue](https://github.com/FraCata00/django-istat-italian-places/issues).
