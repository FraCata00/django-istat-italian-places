from io import BytesIO
from unittest.mock import Mock, patch

import openpyxl
import pytest
from django.core.management import CommandError, call_command

from comuni_italiani.models import Comune, Provincia
from comuni_italiani.utils import italian_localization
from comuni_italiani.utils.italian_localization import (
    COLUMNS,
    OLD_CODE,
    get_comuni_italiani,
)

PROVINCE = "Denominazione dell'Unità territoriale sovracomunale \n(valida a fini statistici)"


def row(code, name, province, sign, old_code=None):
    return {
        "Codice Regione": "20",
        "Denominazione Regione": "Sardegna",
        "Ripartizione geografica": "Isole",
        "Codice Provincia (Storico)(1)": code[:3],
        PROVINCE: province,
        "Sigla automobilistica": sign,
        "Progressivo del Comune (2)": code[3:],
        "Codice Comune formato alfanumerico": code,
        "Denominazione in italiano": name,
        OLD_CODE: str(int(old_code or code)),
    }


def import_rows(*rows):
    with patch("comuni_italiani.management.commands.import_istat_data.get_comuni_italiani", return_value=list(rows)):
        call_command("import_istat_data", force=True)


OLD_ROWS = [
    row("090064", "Sassari", "Sassari", "SS"),
    row("090047", "Olbia", "Sassari", "SS"),
    row("111009", "Carbonia", "Sud Sardegna", "SU"),
]
NEW_ROWS = [
    row("112059", "Sassari", "Sassari", "SS", old_code="090064"),
    row("113017", "Olbia", "Gallura Nord-Est Sardegna", "OT", old_code="090047"),
    row("119005", "Carbonia", "Sulcis Iglesiente", "CI", old_code="111009"),
]


@pytest.mark.django_db
class TestImportIstatData:
    def test_repeated_import_creates_nothing(self):
        import_rows(*OLD_ROWS)
        before = set(Comune.objects.values_list("pk", "code"))
        import_rows(*OLD_ROWS)
        assert set(Comune.objects.values_list("pk", "code")) == before

    def test_comune_with_a_new_code_keeps_its_row(self):
        import_rows(*OLD_ROWS)
        before = dict(Comune.objects.values_list("denomination", "pk"))
        import_rows(*NEW_ROWS)
        assert dict(Comune.objects.values_list("denomination", "pk")) == before
        olbia = Comune.objects.get(denomination="Olbia")
        assert (olbia.code, olbia.progressive, olbia.province.auto_code) == ("113017", 17, "OT")

    def test_province_with_a_new_code_keeps_its_row(self):
        import_rows(*OLD_ROWS)
        before = Provincia.objects.get(denomination="Sassari").pk
        import_rows(*NEW_ROWS)
        sassari = Provincia.objects.get(denomination="Sassari")
        assert (sassari.pk, sassari.code) == (before, "112")

    def test_abolished_province_stays_without_comuni(self):
        import_rows(*OLD_ROWS)
        import_rows(*NEW_ROWS)
        assert Provincia.objects.get(denomination="Sud Sardegna").cities.count() == 0

    def test_empty_database(self):
        import_rows(*NEW_ROWS)
        assert Comune.objects.count() == 3
        assert Provincia.objects.count() == 3


def excel_file(*rows):
    book = openpyxl.Workbook()
    for values in rows:
        book.active.append(values)
    content = BytesIO()
    book.save(content)
    return patch.object(italian_localization.requests, "get", return_value=Mock(content=content.getvalue()))


def test_the_file_is_read_as_text():
    # Numbers become text, "NA" is Napoli and not an empty value, empty rows are skipped.
    data = row("090064", "Sassari", "Sassari", "NA") | {"Denominazione altra lingua": ""}
    values = [None if v == "" else int(v) if k == OLD_CODE else v for k, v in data.items()]
    with excel_file(list(data), values, [None] * len(data)):
        assert get_comuni_italiani() == [data]


@pytest.mark.django_db
@pytest.mark.parametrize("removed", COLUMNS)
def test_a_file_without_a_column_changes_nothing(removed):
    import_rows(*OLD_ROWS)
    before = list(Comune.objects.values())
    data = {k: v for k, v in NEW_ROWS[0].items() if k != removed}
    with excel_file(list(data), list(data.values())), pytest.raises(CommandError) as error:
        call_command("import_istat_data", force=True)
    assert repr(removed) in str(error.value)
    assert list(Comune.objects.values()) == before


@pytest.mark.parametrize("rows", [[], [list(OLD_ROWS[0])]], ids=["empty", "only the header"])
def test_a_file_without_comuni_is_an_error(rows):
    with excel_file(*rows), pytest.raises(CommandError):
        call_command("import_istat_data", force=True)
