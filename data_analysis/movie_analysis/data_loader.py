"""
TMDB Top300 电影数据分析 - 数据加载模块
"""
import pandas as pd

from config import INPUT_FILE, USE_COLUMNS, YEAR_DTYPE


def load_data() -> pd.DataFrame:
    """
    从 CSV 文件加载电影数据，返回指定列的 DataFrame
    """
    return pd.read_csv(
        INPUT_FILE,
        usecols=USE_COLUMNS,
        dtype=YEAR_DTYPE,
    )
