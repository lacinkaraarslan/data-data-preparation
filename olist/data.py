from pathlib import Path
import pandas as pd


class Olist:
    def __init__(self):
        self.csv_path = Path(__file__).resolve().parents[1] / "data" / "csv"

    def get_data(self):
        data = {}

        for file in self.csv_path.iterdir():
            if file.suffix == ".csv":
                key = file.stem
                key = key.replace("olist_", "")
                key = key.replace("_dataset", "")

                df = pd.read_csv(file)
                data[key] = df

        return data