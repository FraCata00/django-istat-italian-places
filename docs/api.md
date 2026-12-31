# API

The API is read-only and uses [Django REST Framework](https://www.django-rest-framework.org/). You can try it on the [public API](https://djangoistat.koyeb.app/), which sleeps when nobody uses it: the first answer can take a few seconds.

## Add it to your project

```python title="urls.py"
from django.urls import include, path

urlpatterns = [
    # ...
    path("comuni_italiani/", include("comuni_italiani.urls")),
]
```

```python title="settings.py"
REST_FRAMEWORK = {
    "DEFAULT_FILTER_BACKENDS": [
        "django_filters.rest_framework.DjangoFilterBackend",
        "rest_framework.filters.SearchFilter",
    ],
    "DEFAULT_PAGINATION_CLASS": "rest_framework.pagination.PageNumberPagination",
    "PAGE_SIZE": 100,
}
```

!!! warning "Without the two filters, the parameters are ignored"

    `?search=roma` then returns every municipality, with no error.

Without pagination, the list of the municipalities has all of them in one answer. The permissions are those of your project.

## Addresses

| Address | Content |
|---|---|
| `/comuni_italiani/regioni/` | Regions, with their provinces |
| `/comuni_italiani/province/` | Provinces, with their region |
| `/comuni_italiani/comuni/` | Municipalities, with their province |

Add the `id` for a single one, as in `/comuni_italiani/comuni/1/`. A single province also has its municipalities, in `cities`.

```json title="GET /comuni_italiani/comuni/?search=roma"
{
  "count": 42,
  "next": null,
  "previous": null,
  "results": [
    {
      "id": 4718,
      "province": {
        "id": 58,
        "code": "058",
        "denomination": "Roma",
        "geographic_partition": "Centro",
        "auto_code": "RM"
      },
      "code": "058091",
      "progressive": 91,
      "denomination": "Roma",
      "geographic_partition": "Centro"
    }
  ]
}
```

The other 41 results are left out here.

## Parameters

| Parameter | For | Finds |
|---|---|---|
| `search` | all | Part of the name. The shortest names come first |
| `code` | all | Part of the ISTAT code |
| `denomination` | all | Part of the name, in alphabetical order |
| `geographic_partition` | all | Part of the area |
| `region_id` | provinces | One or more ids, separated by commas |
| `province_id` | municipalities | One or more ids, separated by commas |
| `province_denomination` | municipalities | One or more full names, separated by commas |
| `progressive` | municipalities | The exact number |

Two parameters together must both match: `?province_denomination=Roma&search=san`.

!!! note "Accents and SQLite"

    On SQLite, `FORLÌ` does not find Forlì, because its search ignores the case of ASCII letters only. PostgreSQL normally does.

## OpenAPI

With [drf-spectacular](https://drf-spectacular.readthedocs.io/), the API has a complete schema: add it to your project as usual.
