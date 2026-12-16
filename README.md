# nem-daily-price-fetcher

Fetch one day of Australian NEM dispatch prices from [NEMweb](https://nemweb.com.au/Reports/ARCHIVE/DispatchIS_Reports/) and get them back as a pandas DataFrame.

## Install

```
pip install -r requirements.txt
```

## Use

```python
from download_and_extract import download_and_extract_to_csv
from DispatchIS_Reports import DispatchIS_Reports

url = "https://nemweb.com.au/Reports/ARCHIVE/DispatchIS_Reports/PUBLIC_DISPATCHIS_20260101.zip"

paths = download_and_extract_to_csv(url)      # 288 CSVs, one per 5-minute interval
result = DispatchIS_Reports(paths[0], "PRICE")
result
```

`download_and_extract_to_csv(url)` downloads the zip into `zips/`, extracts the CSVs into `csv/`, deletes the zip, and returns the CSV paths.

`DispatchIS_Reports(file, name)` parses one CSV and returns the table called `name` (`"PRICE"`, `"REGIONSUM"`, `"INTERCONNECTION"`, …) as a DataFrame.

`main.ipynb` is the same thing in a notebook.

## What the data looks like

- One Archive day is one zip holding 288 nested interval zips, one per 5-minute interval.
- The CSV has **no header row**. Every row starts `I`, `D` or `C`, then the report and the table name. The `I` row is the header, the `D` rows are the data.
- The `PRICE` table has 5 rows per interval, one per `REGIONID` (NSW1, QLD1, SA1, TAS1, VIC1). The price is in `RRP`; `ROP` is the pre-scaling figure and differs on rare flagged rows.
- One day = 1440 rows = 288 intervals × 5 regions. `SETTLEMENTDATE` is in AEMO time (AEST, no daylight saving).
- Parsing a full day's 288 CSVs takes about 10 seconds.

## Licence

The code is free to use. The data inside the zips belongs to AEMO, not to this project.
