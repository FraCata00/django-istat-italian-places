# Models

A `Comune` belongs to a `Provincia`, and a `Provincia` to a `Regione`.

```python
from comuni_italiani.models import Comune, Provincia, Regione
```

## Fields

The names are in Italian for the models and in English for the fields.

| Field | Models | Content |
|---|---|---|
| `code` | all | The ISTAT code, unique, as text: `"058091"` |
| `denomination` | all | The name in Italian |
| `geographic_partition` | all | Nord-ovest, Nord-est, Centro, Sud or Isole |
| `data` | all | The row of the ISTAT file |
| `region` | `Provincia` | Its region |
| `auto_code` | `Provincia` | The two letters of the number plates: `"RM"` |
| `province` | `Comune` | Its province |
| `progressive` | `Comune` | Its number in the province |

From the other side, a region has `provinces` and a province has `cities`:

```python
lazio = Regione.objects.get(denomination="Lazio")
lazio.provinces.count()  # 5

Comune.objects.filter(province__region=lazio).count()  # 378
```

!!! warning "Names are not unique"

    Two municipalities can have the same name: there are two called Livo. To recognise a place, use its `code`.

## Link your models

```python title="models.py"
from django.db import models


class Customer(models.Model):
    city = models.ForeignKey("comuni_italiani.Comune", on_delete=models.PROTECT)
```

An update of the data never deletes a place, and keeps its primary key when ISTAT changes its code: your foreign keys stay valid.

Save only the municipality. Its province can change, as in Sardinia in 2026, and `customer.city.province` always gives the current one.

## In your admin

A list with all the municipalities is slow to open. The package has their admin, with the search, so this is enough:

```python title="admin.py"
from django.contrib import admin

from .models import Customer


@admin.register(Customer)
class CustomerAdmin(admin.ModelAdmin):
    autocomplete_fields = ["city"]
```

## Other columns of ISTAT

`data` has every column of the file, with its Italian name. For example, the cadastral code, used in the tax code:

```python
roma = Comune.objects.get(code="058091")
roma.data["Codice Catastale del Comune"]  # "H501"
```

For a region or a province, `data` is the row of its first municipality in the file.

ISTAT changes the names of the columns from time to time. If your code reads `data`, check it after each update.
