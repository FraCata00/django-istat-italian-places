# Contributing

Bug reports and pull requests are welcome, in English or in Italian. For a new feature, open an issue first.

## Set up

You need Python 3.10 or later.

```sh
git clone https://github.com/FraCata00/django-istat-italian-places.git
cd django-istat-italian-places
python -m venv .venv && source .venv/bin/activate
pip install -e . -r requirements-dev.txt pre-commit
pre-commit install
pytest
```

`pytest -m istat` also imports the current file from the ISTAT site. It takes a few seconds and needs the network.

## Before a pull request

- Add a test that fails without your change.
- Run `ruff check .` and `ruff format .`.
- If you change a model, add its migration:

  ```sh
  DJANGO_SETTINGS_MODULE=comuni_italiani.tests.settings django-admin makemigrations comuni_italiani
  ```

Other projects have foreign keys to these tables. An import must keep the primary key of every place, and must not delete any.

## Wrong data

The data comes from ISTAT and is not corrected here. If a comune is wrong or missing, look for it in the [ISTAT file](https://www.istat.it/classificazione/codici-dei-comuni-delle-province-e-delle-regioni/) first: open an issue if the file is right and the import is not.

## Security

Report a vulnerability in private, from the [Security tab](https://github.com/FraCata00/django-istat-italian-places/security/advisories/new).
