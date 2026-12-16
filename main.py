from download_and_extract import download_and_extract_to_csv
from DispatchIS_Reports import DispatchIS_Reports

url = "https://nemweb.com.au/Reports/ARCHIVE/DispatchIS_Reports/PUBLIC_DISPATCHIS_20260101.zip"

paths = download_and_extract_to_csv(url)
result = DispatchIS_Reports(paths[0], "PRICE")

# print(result) or use a Jupyter Notebook to see the dataframe
