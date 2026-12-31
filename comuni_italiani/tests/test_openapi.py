from io import StringIO

from django.core.management import call_command
from drf_spectacular.generators import SchemaGenerator


def test_the_schema_has_no_warnings():
    call_command("spectacular", validate=True, fail_on_warn=True, stdout=StringIO())


def test_the_schema_has_the_nested_places():
    schemas = SchemaGenerator().get_schema(public=True)["components"]["schemas"]
    assert {"provinces", "provinces_count"} <= schemas["Regione"]["properties"].keys()
    assert "region" not in schemas["ProvinciaSummary"]["properties"]
    assert "cities" in schemas["ProvinciaRetrieve"]["properties"]


def test_every_filter_is_described():
    paths = SchemaGenerator().get_schema(public=True)["paths"]
    parameters = [(path, p) for path, item in paths.items() for p in item["get"].get("parameters", [])]
    assert [(path, p["name"]) for path, p in parameters if not p.get("description")] == []
