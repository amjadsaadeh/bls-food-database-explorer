"""Import food data from an Excel file (.xlsx), ZIP file, or URL into the SQLite database."""

import argparse
import os
import shutil
import sys
import tempfile
import urllib.error
import urllib.request
import zipfile
from contextlib import contextmanager

# Allow running from backend/ directory
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

import openpyxl
from tqdm import tqdm

from app.database import SessionLocal
from app.models import Food


def _find_xlsx_in_zip(zip_path: str, extract_dir: str) -> str | None:
    with zipfile.ZipFile(zip_path, "r") as zf:
        xlsx_files = [
            f
            for f in zf.namelist()
            if f.endswith(".xlsx") and "Daten" in os.path.basename(f)
        ]
        if not xlsx_files:
            all_xlsx = [f for f in zf.namelist() if f.endswith(".xlsx")]
            if all_xlsx:
                print(f'Warning: No xlsx file with "Daten" in name found. Available: {all_xlsx}')
            return None
        if len(xlsx_files) > 1:
            print(f'Warning: Multiple "Daten" xlsx files found: {xlsx_files}')
        target = xlsx_files[0]
        zf.extract(target, extract_dir)
        return os.path.join(extract_dir, target)


@contextmanager
def _get_xlsx_path(source: str):
    is_url = source.startswith("http://") or source.startswith("https://")
    temp_download = None
    temp_extract_dir = None

    try:
        file_path = source

        if is_url:
            suffix = ".zip" if source.lower().endswith(".zip") else ".xlsx"
            with tempfile.NamedTemporaryFile(suffix=suffix, delete=False) as tf:
                temp_download = tf.name

            try:
                print(f"Downloading from: {source}")
                urllib.request.urlretrieve(source, temp_download)
                print("Download complete.")
            except urllib.error.URLError as e:
                os.unlink(temp_download)
                print(f"Error: Failed to download file: {e}", file=sys.stderr)
                raise
            except Exception as e:
                if os.path.exists(temp_download):
                    os.unlink(temp_download)
                print(f"Error: Download error: {e}", file=sys.stderr)
                raise

            file_path = temp_download

        is_zip = file_path.lower().endswith(".zip")

        if is_zip:
            temp_extract_dir = tempfile.mkdtemp()
            print("Extracting ZIP file...")
            xlsx_path = _find_xlsx_in_zip(file_path, temp_extract_dir)
            if not xlsx_path:
                raise ValueError('No xlsx file with "Daten" in name found in ZIP archive.')
            print(f"Found data file: {os.path.basename(xlsx_path)}")
            yield xlsx_path
        else:
            yield file_path

    finally:
        if temp_extract_dir and os.path.exists(temp_extract_dir):
            shutil.rmtree(temp_extract_dir)
        if temp_download and os.path.exists(temp_download):
            os.unlink(temp_download)


def col_to_idx(col_str: str) -> int:
    exp = 0
    idx = 0
    for char in reversed(col_str.upper()):
        idx += (ord(char) - ord("A") + 1) * (26**exp)
        exp += 1
    return idx - 1


def import_foods(source: str) -> None:
    IDX_BLS = col_to_idx("A")
    IDX_NAME = col_to_idx("B")
    IDX_KJ = col_to_idx("D")
    IDX_KCAL = col_to_idx("G")
    IDX_WATER = col_to_idx("J")
    IDX_PROTEIN = col_to_idx("M")
    IDX_FAT = col_to_idx("P")
    IDX_CARBS = col_to_idx("S")
    IDX_FIBRE = col_to_idx("V")
    IDX_IRON = col_to_idx("EO")
    IDX_SUGAR = col_to_idx("HL")
    IDX_OMEGA3 = col_to_idx("LA")
    IDX_VITC = col_to_idx("DN")
    IDX_MAGNESIUM = col_to_idx("EF")
    IDX_ZINC = col_to_idx("ER")
    IDX_VITB12 = col_to_idx("DK")
    IDX_VITA = col_to_idx("AH")
    IDX_CALCIUM = col_to_idx("EC")
    IDX_VITD = col_to_idx("AW")
    IDX_VITB1 = col_to_idx("CG")
    IDX_VITB2 = col_to_idx("CJ")
    IDX_VITB3 = col_to_idx("CM")
    IDX_VITB5 = col_to_idx("CS")
    IDX_VITB6 = col_to_idx("CV")
    IDX_BIOTIN = col_to_idx("CY")
    IDX_IODINE = col_to_idx("EU")
    IDX_COPPER = col_to_idx("EX")
    IDX_MANGANESE = col_to_idx("FA")
    IDX_MOLYBDENUM = col_to_idx("FJ")

    def parse_float(val) -> float:
        try:
            return float(val) if val is not None else 0.0
        except (ValueError, TypeError):
            return 0.0

    with _get_xlsx_path(source) as xlsx_path:
        try:
            workbook = openpyxl.load_workbook(xlsx_path, data_only=True)
        except FileNotFoundError:
            print(f"Error: File not found: {xlsx_path}", file=sys.stderr)
            sys.exit(1)
        except openpyxl.utils.exceptions.InvalidFileException:
            print("Error: Invalid file format. Expected .xlsx file.", file=sys.stderr)
            sys.exit(1)

        sheet = workbook.active
        print("Opened file")

        rows = list(sheet.iter_rows(min_row=2, values_only=True))
        session = SessionLocal()
        count = 0

        try:
            for row in tqdm(rows, desc="Importing foods", unit="item"):
                bls_code = str(row[IDX_BLS]).strip() if row[IDX_BLS] else None
                name = str(row[IDX_NAME]).strip() if row[IDX_NAME] else None

                if not bls_code or not name:
                    continue

                values = {
                    "name": name,
                    "energy_in_kj_per_100g": parse_float(row[IDX_KJ]),
                    "energy_in_kcal_per_100g": parse_float(row[IDX_KCAL]),
                    "water_in_g_per_100g": parse_float(row[IDX_WATER]),
                    "protein_in_g_per_100g": parse_float(row[IDX_PROTEIN]),
                    "fat_in_g_per_100g": parse_float(row[IDX_FAT]),
                    "carbohydrate_in_g_per_100g": parse_float(row[IDX_CARBS]),
                    "fibre_in_g_per_100g": parse_float(row[IDX_FIBRE]),
                    "iron_in_mg_per_100g": parse_float(row[IDX_IRON]),
                    "sugar_in_g_per_100g": parse_float(row[IDX_SUGAR]),
                    "omega3_in_g_per_100g": parse_float(row[IDX_OMEGA3]),
                    "vitc_in_mg_per_100g": parse_float(row[IDX_VITC]),
                    "magnesium_in_mg_per_100g": parse_float(row[IDX_MAGNESIUM]),
                    "zinc_in_mg_per_100g": parse_float(row[IDX_ZINC]),
                    "vitb12_in_mug_per_100g": parse_float(row[IDX_VITB12]),
                    "vita_in_mug_per_100g": parse_float(row[IDX_VITA]),
                    "calcium_in_mg_per_100g": parse_float(row[IDX_CALCIUM]),
                    "vitd_in_mug_per_100g": parse_float(row[IDX_VITD]),
                    "vitb1_in_mg_per_100g": parse_float(row[IDX_VITB1]),
                    "vitb2_in_mg_per_100g": parse_float(row[IDX_VITB2]),
                    "vitb3_in_mg_per_100g": parse_float(row[IDX_VITB3]),
                    "vitb5_in_mg_per_100g": parse_float(row[IDX_VITB5]),
                    "vitb6_in_mug_per_100g": parse_float(row[IDX_VITB6]),
                    "biotin_in_mug_per_100g": parse_float(row[IDX_BIOTIN]),
                    "iodine_in_mug_per_100g": parse_float(row[IDX_IODINE]),
                    "copper_in_mug_per_100g": parse_float(row[IDX_COPPER]),
                    "manganese_in_mug_per_100g": parse_float(row[IDX_MANGANESE]),
                    "molybdenum_in_mug_per_100g": parse_float(row[IDX_MOLYBDENUM]),
                    "data_source": "bls",
                }

                existing = session.query(Food).filter_by(bls_code=bls_code).first()
                if existing:
                    for k, v in values.items():
                        setattr(existing, k, v)
                else:
                    session.add(Food(bls_code=bls_code, **values))

                count += 1

            session.commit()
            print(f"Successfully imported {count} foods.")
        except Exception as e:
            session.rollback()
            print(f"Error during import: {e}", file=sys.stderr)
            raise
        finally:
            session.close()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Import food data from xlsx/zip/URL")
    parser.add_argument("file_path", help="Path to .xlsx/.zip file or HTTP(S) URL")
    args = parser.parse_args()
    import_foods(args.file_path)
