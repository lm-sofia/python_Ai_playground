"""
TMDB Top300 电影数据分析 - 图表绘制模块
包含 4 张统计图表的绘制函数
"""
import matplotlib.pyplot as plt
import pandas as pd
from matplotlib.axes import Axes

from config import (
    FIG_COLS,
    FIG_DPI,
    FIG_HSPACE,
    FIG_ROWS,
    FIG_SIZE,
    FIG_TITLE,
    FIG_WSPACE,
    FONT_FAMILY,
    SCORE_MERGE_THRESHOLD,
)

# 设置中文显示
plt.rcParams['font.sans-serif'] = [FONT_FAMILY]


def create_figure():
    """创建 2x2 画布并返回 figure 和 axes"""
    fig, axes = plt.subplots(nrows=FIG_ROWS, ncols=FIG_COLS, figsize=FIG_SIZE, dpi=FIG_DPI)
    fig.subplots_adjust(hspace=FIG_HSPACE, wspace=FIG_WSPACE)
    fig.suptitle(FIG_TITLE, fontsize=22, x=0.5, y=0.99)
    return fig, axes


def filter_chinese_movies(data: pd.DataFrame) -> pd.DataFrame:
    """过滤出语言包含中文的电影数据（排除 '-' 等非语言标记）"""
    pattern = r'[\x{4e00}-\x{9fa5}]'
    lang = data["语言"].fillna('').astype(str)
    cond_not_dash = lang != "-"
    cond_has_chinese = lang.str.contains(pattern, regex=True, na=False)
    return data[cond_not_dash & cond_has_chinese]


def plot_yearly_trend(data: pd.DataFrame, ax: Axes):
    """
    图表1：每年上映电影数量变化折线图
    统计 Top300 中每一年上映的电影数量趋势
    """
    year_count = data.groupby('年份')['年份'].count()
    min_year = year_count.idxmin()
    max_year = year_count.idxmax()
    plot_x = [x for x in range(min_year, max_year + 1)]
    plot_y = [int(year_count.get(x, 0)) for x in plot_x]

    ax.plot(plot_x, plot_y, color='g', linewidth=2)
    ax.set_title('每年上映电影数量变化折线图', fontsize=18, x=0.5, y=1.05)
    ax.set_xlabel('年份', fontsize=14)
    ax.set_ylabel('电影数量', fontsize=14)
    ax.set_xticks(plot_x[::10])
    ax.set_yticks([x for x in range(0, 31, 5)])
    ax.grid(linestyle='--', alpha=0.5)


def plot_language_distribution(data: pd.DataFrame, ax: Axes):
    """
    图表2：不同语言电影数量柱状图
    统计中文电影中各语言的数量分布
    """
    data_cn = filter_chinese_movies(data)
    language_count = data_cn.groupby('语言')['语言'].count().sort_values(ascending=False)

    x_language = language_count.index.tolist()
    y_language = language_count.values.tolist()

    ax.bar(x_language, y_language, color='orange', width=0.6)
    ax.set_title('不同语言电影数量柱状图', fontsize=18, x=0.5, y=1.05)
    ax.set_xlabel('语言', fontsize=14)
    ax.set_ylabel('电影数量', fontsize=14)
    ax.grid(linestyle='--', alpha=0.5)
    ax.tick_params(axis='x', rotation=45)


def plot_type_distribution(data: pd.DataFrame, ax: Axes):
    """
    图表3：不同类型电影数量柱状图
    统计中文电影中各类型的数量分布（一部电影可能含多个类型）
    """
    data_cn = filter_chinese_movies(data)
    type_count = {}
    for movie_type in data_cn['类型'].dropna().str.split(','):
        for type_item in movie_type:
            type_count[type_item] = type_count.get(type_item, 0) + 1

    x_types = list(type_count.keys())
    y_types = list(type_count.values())

    ax.bar(x_types, y_types, color='yellow', width=0.6)
    ax.set_title('不同类型电影数量饼状图', fontsize=18, x=0.5, y=1.05)
    ax.set_xlabel('类型', fontsize=14)
    ax.set_ylabel('电影数量', fontsize=14)
    ax.grid(linestyle='--', alpha=0.5)
    ax.tick_params(axis='x', rotation=45)


def plot_score_distribution(data: pd.DataFrame, ax: Axes):
    """
    图表4：电影评分比例饼状图
    统计各评分的占比，低于阈值的评分合并为"其他"
    """
    data_cn = filter_chinese_movies(data)
    score_count = data_cn.groupby('评分')['评分'].count()
    total = score_count.sum()

    large_count = score_count.loc[score_count >= total * SCORE_MERGE_THRESHOLD].copy()
    small_count = score_count.loc[score_count < total * SCORE_MERGE_THRESHOLD]
    if small_count.shape[0] > 0:
        large_count['其他'] = small_count.sum()

    scores_labels = list(large_count.index)
    scores_values = list(large_count.values)

    ax.pie(scores_values, labels=scores_labels, autopct='%1.1f%%', startangle=0, radius=1.1)
    ax.set_title('电影评分比例饼状图', fontsize=18, x=0.5, y=1.05)
    ax.legend(loc='lower center', bbox_to_anchor=(0.5, -0.3), ncol=3)
