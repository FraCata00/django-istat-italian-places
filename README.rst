===========================
django-istat-italian-places
===========================

|pypi| |tests| |license| |codeql| |deepwiki|

.. |pypi| image:: https://img.shields.io/pypi/v/django-istat-italian-places
   :target: https://pypi.org/project/django-istat-italian-places/
   :alt: Version on PyPI

.. |tests| image:: https://img.shields.io/github/actions/workflow/status/FraCata00/django-istat-italian-places/tests.yml?branch=main&label=tests
   :target: https://github.com/FraCata00/django-istat-italian-places/actions/workflows/tests.yml
   :alt: Tests

.. |license| image:: https://img.shields.io/github/license/FraCata00/django-istat-italian-places
   :target: https://github.com/FraCata00/django-istat-italian-places/blob/main/LICENSE
   :alt: License

.. |codeql| image:: https://github.com/FraCata00/django-istat-italian-places/workflows/CodeQL/badge.svg
   :target: https://github.com/FraCata00/django-istat-italian-places/actions?query=workflow%3ACodeQL
   :alt: CodeQL

.. |deepwiki| image:: https://deepwiki.com/badge.svg
   :target: https://deepwiki.com/FraCata00/django-istat-italian-places
   :alt: Ask DeepWiki

The regions, provinces and municipalities of Italy as Django models, with the admin and a
read-only API. One command imports them from the `official ISTAT list`_ and updates them.

`Try the public API`_: it answers after a few seconds if nobody has used it for a while.

.. _official ISTAT list: https://www.istat.it/classificazione/codici-dei-comuni-delle-province-e-delle-regioni/
.. _Try the public API: https://djangoistat.koyeb.app/comuni_italiani/comuni/?search=roma

Quick start
-----------

It needs Python 3.10 or later and Django 4.2 or later.

1. Install the package::

    pip install django-istat-italian-places

2. Add the apps and the API filters to your settings:

   .. code-block:: python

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

   Without the filters, the API ignores ``?search=`` and the other parameters. It uses the
   permissions and the pagination of your project.

3. Add the API to your ``urls.py``. Skip this step if you only need the models:

   .. code-block:: python

    path("comuni_italiani/", include("comuni_italiani.urls")),

4. Create the tables and import the data::

    python manage.py migrate
    python manage.py import_istat_data

   The command asks for confirmation: ``--force`` skips the question.

Models
------

A ``Comune`` belongs to a ``Provincia``, and a ``Provincia`` to a ``Regione``. Point your own
models to them:

.. code-block:: python

    from django.db import models


    class Customer(models.Model):
        city = models.ForeignKey("comuni_italiani.Comune", on_delete=models.PROTECT)

.. code-block:: python

    from comuni_italiani.models import Comune

    roma = Comune.objects.get(denomination="Roma")
    roma.code                          # "058091"
    roma.province.auto_code            # "RM"
    roma.province.region.denomination  # "Lazio"

The ``data`` field of each model keeps the original row of the ISTAT file, with the columns that
have no field of their own, such as the cadastral code.

API
---

================================ ==============================================
Address                          Content
================================ ==============================================
``/comuni_italiani/regioni/``    Regions, with their provinces
``/comuni_italiani/province/``   Provinces; the page of one lists its comuni
``/comuni_italiani/comuni/``     Municipalities, with their province
================================ ==============================================

Add the ``id`` for a single one, as in ``/comuni_italiani/comuni/1/``. The parameters are:

- ``search``: part of the name. The shortest names come first, so "roma" finds Roma before Romagnese.
- ``code``, ``denomination``, ``geographic_partition``: part of the value.
- ``region_id`` for the provinces and ``province_id`` for the municipalities: one or more ids,
  separated by commas.
- ``province_denomination`` and ``progressive``, only for the municipalities: the exact value.

Updating the data
-----------------

Run ``import_istat_data`` again. The rows keep their primary key, also when ISTAT changes the code
of a municipality or of a province, as in Sardinia in 2026.

Places that no longer exist are not deleted, because your records can point to them.
The `release notes`_ say what to check when the change is large.

.. _release notes: https://github.com/FraCata00/django-istat-italian-places/releases

Development
-----------

::

    pip install -e . -r requirements-dev.txt
    pytest

License
-------

BSD: see the `LICENSE`_ file.

.. _LICENSE: https://github.com/FraCata00/django-istat-italian-places/blob/main/LICENSE
