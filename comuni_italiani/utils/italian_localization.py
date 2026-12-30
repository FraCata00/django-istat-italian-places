from io import BytesIO

import openpyxl
import requests

URL = "https://www.istat.it/storage/codici-unita-amministrative/Elenco-comuni-italiani.xlsx"

# The code each comune had before the new provinces of Sardinia, in force since 2026.
OLD_CODE = "Codice Comune numerico con 107 Province (dal 2017 al 2025)"


# The columns that the import reads.
COLUMNS = [
    "Codice Regione",
    "Denominazione Regione",
    "Ripartizione geografica",
    "Codice Provincia (Storico)(1)",
    "Denominazione dell'Unità territoriale sovracomunale \n(valida a fini statistici)",
    "Sigla automobilistica",
    "Codice Comune formato alfanumerico",
    "Progressivo del Comune (2)",
    "Denominazione in italiano",
    OLD_CODE,
]


def get_comuni_italiani():
    """
    Get the list of all italian cities, provinces and region from ISTAT

    - One dict for each comune, with the columns of the file as keys and text as values
    - ISTAT also has the same list as a CSV file, but stopped updating it in January 2024
    - Raises ValueError if the file has no rows, or not the columns that the import reads
    """

    response = requests.get(URL, timeout=60)
    response.raise_for_status()

    workbook = openpyxl.load_workbook(BytesIO(response.content), read_only=True)
    rows = workbook.worksheets[0].iter_rows(values_only=True)
    header = next(rows, ())
    missing = [column for column in COLUMNS if column not in header]
    if missing:
        raise ValueError(f"the ISTAT file has changed, these columns are missing: {missing}")

    comuni = [
        {key: "" if value is None else str(value) for key, value in zip(header, row, strict=False) if key}
        for row in rows
        if row[0]
    ]
    if not comuni:
        raise ValueError("the ISTAT file has no comuni")
    return comuni
