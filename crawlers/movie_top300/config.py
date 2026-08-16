"""
TMDB 高分电影爬虫 - 配置文件
集中管理所有 URL、请求参数和常量
"""
import os

# ============================================================
# 路径配置
# ============================================================
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")
OUTPUT_FILE = "movie_top300.csv"

# ============================================================
# 请求 URL
# ============================================================
# 第 1 页使用榜单页面，后续页使用 discover 接口
URL_PAGE1 = "https://www.themoviedb.org/movie/top-rated"
URL_DISCOVER = "https://www.themoviedb.org/discover/movie/items"
HOST = "https://www.themoviedb.org"

# ============================================================
# 请求参数（discover 接口）
# ============================================================
DISCOVER_PARAMS = {
    "certification_country": "CN",
    "include_adult": "false",
    "include_softcore": "false",
    "release_date.lte": "2027-02-05",
    "show_me": "everything",
    "sort_by": "vote_average.desc",
    "vote_average.gte": "0",
    "vote_average.lte": "10",
    "vote_count.gte": "300",
    "watch_region": "CN",
    "with_runtime.gte": "0",
    "with_runtime.lte": "400",
}

# ============================================================
# 抓取配置
# ============================================================
TOTAL_PAGES = 15          # 共抓取 15 页（约 300 部电影）
REQUEST_TIMEOUT = 60      # 请求超时时间（秒）

# ============================================================
# CSV 表头字段
# ============================================================
CSV_FIELDNAMES = [
    "电影名", "年份", "上映时间", "类型", "时长",
    "评分", "语言", "导演", "作者", "宣传语", "简介",
]
