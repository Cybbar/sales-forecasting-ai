import pandas as pd
from pathlib import Path

class DataLoader:

    @staticmethod
    def load_csv(file_path: Path) -> pd.DataFrame:
        """
        Load a CSV file into a DataFrame.
        """

        try:
            df = pd.read_csv(file_path)

            print(f"Loaded {len(df):,} rows")
            print(f"Columns: {len(df.columns)}")

            return df

        except FileNotFoundError:
            raise FileNotFoundError(f"{file_path} not found.")

        except Exception as e:
            raise Exception(e)