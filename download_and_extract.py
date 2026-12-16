import os
import urllib.request
import io
import zipfile


def create_zip_folder():
    zip_folder = "zips"
    os.makedirs(zip_folder, exist_ok=True)
    return zip_folder


def download_zip_file(url: str, zip_folder):
    name = url.split("/")[-1]
    zip_path = os.path.join(zip_folder, name)
    if os.path.exists(zip_path):
        print(f"{name} zip file downloaded")
        return zip_path
    with urllib.request.urlopen(url, timeout=60) as r:
        open(zip_path, "wb").write(r.read())
        return zip_path


def create_csv_folder():
    csv_folder = "csv"
    os.makedirs(csv_folder, exist_ok=True)
    return csv_folder


def unzip_batch(zip_path, csv_folder):
    paths = []
    with zipfile.ZipFile(zip_path) as z:
        for member in z.namelist():
            blob = z.read(member)
            if member.upper().endswith(".ZIP"):
                with zipfile.ZipFile(io.BytesIO(blob)) as z2:
                    for inner in z2.namelist():
                        p = os.path.join(csv_folder, inner)  # csv_folder, not zip_path
                        open(p, "wb").write(z2.read(inner))
                        paths.append(p)
            else:
                p = os.path.join(csv_folder, member)
                open(p, "wb").write(blob)
                paths.append(p)
    return paths


def download_and_extract_to_csv(url) -> list:
    zip_folder = create_zip_folder()
    zip_path = download_zip_file(url, zip_folder)
    csv_folder = create_csv_folder()
    paths = unzip_batch(zip_path, csv_folder)
    for f in os.listdir("zips"):
        os.remove(os.path.join("zips", f))
    return paths
