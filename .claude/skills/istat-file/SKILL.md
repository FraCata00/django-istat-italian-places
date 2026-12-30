---
name: istat-file
description: Adapt the import to a new ISTAT file. Use when istat-file.yml or `pytest -m istat` fails, when a column is missing, or when comuni or provinces change.
---

## 1. Find what changed

Run `pytest -m istat` and read the error. If it is a network error or a 5xx, the site of ISTAT is down: try again later and change nothing.

Otherwise download the file from `URL` in `comuni_italiani/utils/italian_localization.py`, and compare its header with `COLUMNS` using `repr()`: the names contain line breaks and spaces at the end.

If the address no longer works, find the new one on the [page of ISTAT](https://www.istat.it/classificazione/codici-dei-comuni-delle-province-e-delle-regioni/).

## 2. Choose the previous code

`OLD_CODE` is the column with the code that each comune had before the last change. It is how a comune with a new code keeps its row, and the foreign keys of the projects.

When the provinces change, ISTAT adds a column for the period that has just ended. Compare the columns with the codes in a database made with the last release: the right one has the most matches. Comuni without a match must all be new or merged ones: look up each of them.

A project may skip a release. If the new column does not contain the codes of the release before, the import must also read the old column.

## 3. Prove that the rows stay

1. Import the data with the last release from PyPI, and save `code`, `denomination` and `pk` of every comune and province.
2. Import the new file with your code in the same database.
3. Compare. Explain every `pk` that now has another name, every new row, and every place that is no longer in the file.

Add a test with a few real rows for each kind of change, as in `test_import_istat_data.py`.

## 4. Tell the projects

List for the release notes the provinces and comuni that no longer exist, the new ones, and those that changed province. Then use the `release` skill: until a new version is out, the import is broken for everyone.
