"""
TMDB 高分电影爬虫 - 核心抓取逻辑
负责发送请求、解析页面、提取电影详情
"""
import requests
from lxml import html

from config import HOST, REQUEST_TIMEOUT, URL_DISCOVER, URL_PAGE1, DISCOVER_PARAMS
from utils import clean_duration, clean_release_date, clean_year


def fetch_page(url: str, method: str = "GET", data: dict = None) -> str:
    """
    发送 HTTP 请求并返回响应文本
    """
    if method == "POST":
        response = requests.post(url, data=data, timeout=REQUEST_TIMEOUT)
    else:
        response = requests.get(url, timeout=REQUEST_TIMEOUT)
    return response.text


def get_movie_detail(movie_url: str) -> dict:
    """
    抓取单部电影的详情页面，返回结构化数据字典
    """
    response_text = fetch_page(movie_url)
    doc = html.fromstring(response_text)

    # 使用 XPath 提取各字段
    movie_names = doc.xpath('//*[@id="original_header"]/div[2]/section/div[1]/h2/a/text()')
    movie_years = doc.xpath('//*[@id="original_header"]/div[2]/section/div[1]/h2/span/text()')
    movie_times = doc.xpath('//*[@id="original_header"]/div[2]/section/div[1]/div/span[2]/text()')
    movie_types = doc.xpath('//*[@id="original_header"]/div[2]/section/div[1]/div/span[3]/a/text()')
    movie_durations = doc.xpath('//*[@id="original_header"]/div[2]/section/div[1]/div/span[4]/text()')
    movie_scores = doc.xpath('//*[@id="consensus_pill"]/div/div[1]/div/div/@data-percent')
    movie_languages = doc.xpath('//*[@id="media_v4"]/div/div/div[2]/div/section/div[1]/div/section[1]/p[3]/text()')
    movie_directors = doc.xpath('//*[@id="original_header"]/div[2]/section/div[3]/ol/li[2]/p[1]/a/text()')
    movie_authors = doc.xpath('//*[@id="original_header"]/div[2]/section/div[3]/ol/li[@class="profile"]/p/a/text()')
    movie_slogans = doc.xpath('//*[@id="original_header"]/div[2]/section/div[3]/h3[1]/text()')
    movie_descriptions = doc.xpath('//*[@id="original_header"]/div[2]/section/div[3]/div/p/text()')

    return {
        "电影名": movie_names[0].strip() if movie_names else "",
        "年份": clean_year(movie_years),
        "上映时间": clean_release_date(movie_times),
        "类型": ",".join(movie_types).strip() if movie_types else "",
        "时长": clean_duration(movie_durations),
        "评分": movie_scores[0].strip() if movie_scores else "",
        "语言": movie_languages[0].strip() if movie_languages else "",
        "导演": ",".join(movie_directors).strip() if movie_directors else "",
        "作者": ",".join(movie_authors).strip() if movie_authors else "",
        "宣传语": movie_slogans[0].strip() if movie_slogans else "",
        "简介": movie_descriptions[0].strip() if movie_descriptions else "",
    }


def scrape_all_pages(total_pages: int) -> list[dict]:
    """
    遍历所有分页，抓取电影详情列表
    第 1 页使用榜单 URL，第 2 页起使用 discover 接口（POST）
    """
    all_movies = []
    params = DISCOVER_PARAMS.copy()

    for page_num in range(1, total_pages + 1):
        print(f"正在抓取第 {page_num}/{total_pages} 页...")

        if page_num == 1:
            response_text = fetch_page(URL_PAGE1)
        else:
            params["page"] = page_num
            response_text = fetch_page(URL_DISCOVER, method="POST", data=params)

        doc = html.fromstring(response_text)
        movie_list = doc.xpath(f'//*[@id="page_{page_num}"]/div/div/div')

        for movie in movie_list:
            movie_urls = movie.xpath('./div/div/a/@href')
            if movie_urls:
                movie_info_url = HOST + movie_urls[0]
                movie_info = get_movie_detail(movie_info_url)
                all_movies.append(movie_info)

    return all_movies
