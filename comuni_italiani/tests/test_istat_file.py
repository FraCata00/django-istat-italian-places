"""Imports the file that is on the ISTAT site now. Runs every week in GitHub Actions."""

import pytest
from django.core.management import call_command

from comuni_italiani.models import Comune, Provincia, Regione


@pytest.mark.istat
@pytest.mark.django_db
def test_the_current_file_can_be_imported():
    call_command("import_istat_data", force=True)
    before = dict(Comune.objects.values_list("code", "pk"))
    assert Regione.objects.count() == 20
    assert Provincia.objects.count() > 100
    assert len(before) > 7500
    roma = Comune.objects.get(denomination="Roma")
    assert (roma.province.auto_code, roma.province.region.denomination) == ("RM", "Lazio")

    call_command("import_istat_data", force=True)
    assert dict(Comune.objects.values_list("code", "pk")) == before
