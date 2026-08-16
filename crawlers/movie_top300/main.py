"""
TMDB 高分电影爬虫 - 程序入口
运行方式：python main.py
"""
import csv
import os

from config import CSV_FIELDNAMES, DATA_DIR, OUTPUT_FILE, TOTAL_PAGES
from scraper import scrape_all_pages


def save_to_csv(movies: list[dict]):
    """将电影数据保存为 CSV 文件"""
    os.makedirs(DATA_DIR, exist_ok=True)
    file_path = os.path.join(DATA_DIR, OUTPUT_FILE)

    with open(file_path, "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=CSV_FIELDNAMES)
        writer.writeheader()
        writer.writerows(movies)

    print(f"保存完成：{file_path}，共 {len(movies)} 部电影")


def main():
    print("=" * 40)
    print("TMDB 高分电影 Top300 爬虫 启动")
    print("=" * 40)

    # 抓取所有分页数据
    all_movies = scrape_all_pages(TOTAL_PAGES)

    # 保存为 CSV
    save_to_csv(all_movies)

    print("爬虫运行结束。")


if __name__ == "__main__":
    main()
