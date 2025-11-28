import config as cfg
from reference_functions import log as log

# >>> ************************************************************************************************************ <<< #

import os
import pandas as pd


def read_data_from_excel_file(folder_path: str, file_name: str, sheet_name: str):
    """Load data from a specified Excel file and sheet into a pandas DataFrame."""

    global reference_file
    try:
        # Step 1: Read Excel file
        log(1, f"⬜ Load data from Excel file: '{file_name}' with sheet name: '{sheet_name}' to Dataframe.")

        # Construct the full file path using the input file_name
        reference_file = os.path.join(folder_path, file_name)

        # Use the input sheet_name in pd.read_excel
        data_df = pd.read_excel(reference_file, sheet_name=sheet_name).fillna('')

        log(2, "✅ Data loaded successfully from Excel file.")
        return data_df

    except FileNotFoundError:
        log(5, f"Error: The file '{reference_file}' was not found.")
        return False
    except ValueError as ve:
        # This often catches errors related to the sheet name not existing
        log(5, f"Error reading sheet '{sheet_name}': {ve}")
        return False
    except Exception as e:
        log(5, f"Error: {e}")
        return False

# cfg.primary_path holds the directory where the file is located
df = read_data_from_excel_file(cfg.primary_path, cfg.file_name, cfg.sheet_name)
print(df)
