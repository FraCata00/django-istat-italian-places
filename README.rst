|license| |release| |deepwiki| |build| |issues| |codeql|

.. |license| image:: https://img.shields.io/github/license/FraCata00/django-istat-italian-places
   :alt: License

.. |release| image:: https://img.shields.io/github/v/release/FraCata00/django-istat-italian-places
   :alt: GitHub release

.. |deepwiki| image:: https://deepwiki.com/badge.svg
   :target: https://deepwiki.com/FraCata00/django-istat-italian-places
   :alt: Ask DeepWiki

.. |build| image:: https://img.shields.io/github/actions/workflow/status/FraCata00/django-istat-italian-places/python-publish.yml
   :alt: Build status

.. |issues| image:: https://img.shields.io/github/issues/FraCata00/django-istat-italian-places
   :alt: GitHub issues

.. |codeql| image:: https://github.com/FraCata00/django-istat-italian-places/workflows/CodeQL/badge.svg
   :target: https://github.com/FraCata00/django-istat-italian-places/actions?query=workflow%3ACodeQL
   :alt: CodeQL

===============================
Django ISTAT API italian places
===============================

Django ISTAT is a Django app to localize the ISTAT API.
The result is a Django app that you can plug into your existing Django project to localize the ISTAT API.

- The resources are: Region, Provinces and Cities.
- The data are taken from the ISTAT API (https://www.istat.it/it/archivio/6789)

Detailed documentation is in the "docs" directory.

Quick start
-----------

1. Add "comuni_italiani", "rest_framework" and "django_filters" to your INSTALLED_APPS setting like this::

    INSTALLED_APPS = [
        ...,
        "rest_framework",
        "django_filters",
        "comuni_italiani",
    ]

   The API filters and ``?search=`` rely on the django-filter and DRF search backends::

    REST_FRAMEWORK = {
        "DEFAULT_FILTER_BACKENDS": [
            "django_filters.rest_framework.DjangoFilterBackend",
            "rest_framework.filters.SearchFilter",
        ],
    }

2. Include the polls URLconf in your project urls.py like this::

    path("comuni_italiani/", include("comuni_italiani.urls")),

3. Run ``python manage.py migrate`` to create the comuni_italiani models.

4. Start the development server

5. Run the management command to populate the database with the ISTAT API data::

    ``python manage.py import_istat_data``

    (If use the --force option, the command start without asking for confirmation)

   Run it again to update the data. The rows keep their primary key, also when ISTAT
   changes the code of a comune or of a province, as in Sardinia in 2026. Comuni and
   provinces that no longer exist are not deleted.

6. Visit http://127.0.0.1:8000/comuni-italiani/ to view the API index.

7. Visit http://127.0.0.1:8000/comuni-italiani/regioni/ to view the API regioni.

8. Visit http://127.0.0.1:8000/comuni-italiani/province/ to view the API province.

9. Visit http://127.0.0.1:8000/comuni-italiani/comuni/ to view the API cities.
