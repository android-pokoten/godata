import os
import shutil
import pandas as pd

from pathlib import Path

# loader.py があるディレクトリ
CORE_DIR = Path(__file__).resolve().parent
# プロジェクトルート
BASE_DIR = CORE_DIR.parent.parent
# データディレクトリ
DATA_DIR = BASE_DIR / "data"

def load_species():
    path = DATA_DIR / "species.csv"
    df = pd.read_csv(path)

    # species_id の _normal 付きデータは除外する
    df = df[~df["species_id"].str.contains("_normal", case=False, na=False)]

    for col in ["elitefast", "elitecharge", "evolves_to", "evolves_from"]:
        if col in df.columns:
            df[col] = df[col].fillna("")

    return df

def load_moves():
    path = DATA_DIR / "moves.csv"
    return pd.read_csv(path)

def load_individuals():
    path = DATA_DIR / "individuals.csv"
    temp_path = DATA_DIR / "tmp.individuals.csv"

    if not os.path.exists(path):
        # データファイルが存在しない場合はテンプレートをコピーする
        shutil.copy(temp_path, path)

    # データファイルを読み込む
    df = pd.read_csv(path)

    # NaN を False に置き換え
    df["is_shadow"] = (
        df["is_shadow"]
            .fillna(False)
            .map(lambda x: True if x in [True, "True", 1] else False)
    )
    df["is_purified"] = (
        df["is_purified"]
            .fillna(False)
            .map(lambda x: True if x in [True, "True", 1] else False)
    )
    return df

def load_opponents():
    path = DATA_DIR / "opponents.csv"
    temp_path = DATA_DIR / "tmp.opponents.csv"

    if not os.path.exists(path):
        # データファイルが存在しない場合はテンプレートをコピーする
        shutil.copy(temp_path, path)

    # データファイルを読み込む
    df = pd.read_csv(path)

    return df
