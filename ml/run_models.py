from pathlib import Path

import pandas as pd

from models.train_MLmodels import train_models
from PreProcess import PreProcess

ML_DIR = Path(__file__).resolve().parent
DATA_PATH = ML_DIR / "data" / "Snappfood.csv"
RESULT_PATH = ML_DIR / "results" / "result_ml.csv"


def main():
    df = pd.read_csv(DATA_PATH)
    result = train_models(df, PreProcess)
    result.to_csv(RESULT_PATH)
    print(f"result saved in <<{RESULT_PATH}>>")


if __name__ == "__main__":
    main()
