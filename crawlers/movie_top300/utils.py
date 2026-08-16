"""
TMDB 高分电影爬虫 - 数据清洗工具
提供年份、时长、上映时间等字段的清洗函数
"""
import re


def clean_year(movie_years: list[str]) -> str:
    """
    清洗年份：从 ['(2026)'] 格式提取为 '2026'
    """
    year = movie_years[0].strip() if movie_years else ""
    return year.replace("(", "").replace(")", "")


def clean_duration(movie_durations: list[str]) -> int:
    """
    清洗时长：将 '2h 30m' 格式转换为分钟数（int）
    示例：'1h 45m' → 105，'2h' → 120，'45m' → 45
    """
    duration_str = movie_durations[0].strip() if movie_durations else ""
    hours = re.search(r"\d+(?=h)", duration_str)
    minutes = re.search(r"\d+(?=m)", duration_str)
    h = int(hours.group()) if hours else 0
    m = int(minutes.group()) if minutes else 0
    return h * 60 + m


def clean_release_date(movie_dates: list[str]) -> str:
    """
    清洗上映时间：从完整文本中提取 'YYYY-MM-DD' 格式日期
    """
    date_str = movie_dates[0].strip() if movie_dates else ""
    result = re.match(r"\d{4}-\d{2}-\d{2}", date_str)
    return result.group() if result else ""
