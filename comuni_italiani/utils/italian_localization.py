from io import BytesIO

import openpyxl
import requests

"""
Directly from ISTAT file at `https://www.istat.it/storage/codici-unita-amministrative/Elenco-comuni-italiani.xlsx`

Fonte: ISTAT
Archive: `https://www.istat.it/it/archivio/6789`

Example of data GET from ISTAT:

```json
[
    {
        "Codice Regione": "01",
        "Codice dell'Unità territoriale sovracomunale \n(valida a fini statistici)": "006",
        "Codice Provincia (Storico)(1)": "006",
        "Progressivo del Comune (2)": " 160 ",
        "Codice Comune formato alfanumerico": "006160",
        "Denominazione (Italiana e straniera)": "Serravalle Scrivia",
        "Denominazione in italiano": "Serravalle Scrivia",
        "Denominazione altra lingua": "",
        "Codice Ripartizione Geografica": "1",
        "Ripartizione geografica": "Nord-ovest",
        "Denominazione Regione": "Piemonte",
        "Denominazione dell'Unità territoriale sovracomunale \n(valida a fini statistici)": "Alessandria",
        "Tipologia di Unità territoriale sovracomunale ": "1",
        "Flag Comune capoluogo di provincia/città metropolitana/libero consorzio": "0",
        "Sigla automobilistica": "AL",
        "Codice Comune formato numerico": "6160",
        "Codice Comune numerico con 110 province (dal 2010 al 2016)": "6160",
        "Codice Comune numerico con 107 province (dal 2006 al 2009)": "6160",
        "Codice Comune numerico con 103 province (dal 1995 al 2005)": "6160",
        "Codice Catastale del comune": "I657",
        "Codice NUTS1 2010": "ITC",
        "Codice NUTS2 2010 (3) ": "ITC1",
        "Codice NUTS3 2010": "ITC18",
        "Codice NUTS1 2021": "ITC",
        "Codice NUTS2 2021 (3) ": "ITC1",
        "Codice NUTS3 2021": "ITC18",
    },
    ...
]
```
"""

URL = "https://www.istat.it/storage/codici-unita-amministrative/Elenco-comuni-italiani.xlsx"

# The code each comune had before the new provinces of Sardinia, in force since 2026.
OLD_CODE = "Codice Comune numerico con 107 Province (dal 2017 al 2025)"


def get_comuni_italiani():
    """
    Get the list of all italian cities, provinces and region from ISTAT

    - One dict for each comune, with the columns of the file as keys and text as values
    - ISTAT also has the same list as a CSV file, but stopped updating it in January 2024
    """

    response = requests.get(URL, timeout=60)
    response.raise_for_status()

    workbook = openpyxl.load_workbook(BytesIO(response.content), read_only=True)
    rows = workbook.worksheets[0].iter_rows(values_only=True)
    header = next(rows)

    return [
        {key: "" if value is None else str(value) for key, value in zip(header, row) if key}
        for row in rows
        if row[0]
    ]
