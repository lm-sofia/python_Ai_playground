# TMDB 高分电影 Top300 爬虫

自动抓取 [TMDB（The Movie Database）](https://www.themoviedb.org) 高分电影榜单 Top300 数据，提取 11 个维度的电影详情信息，经数据清洗后保存为 CSV 文件。

## 项目简介

本项目是一个垂直爬虫应用，目标网站为 TMDB 的 Top Rated 榜单页面。程序按照以下流程自动运行：

1. 分页遍历榜单（共 15 页，约 300 部电影），第 1 页走榜单页面，第 2 页起走 discover 接口
2. 逐部进入电影详情页，提取电影名、年份、评分、导演等 11 个字段
3. 使用正则表达式对年份、时长、上映时间进行格式清洗
4. 将清洗后的数据持久化到 CSV 文件，可直接用 Excel 打开分析

## 技术栈

| 技术 | 用途 |
|------|------|
| Python 3.12 | 开发语言 |
| [Requests](https://requests.readthedocs.io/) | 发送 HTTP GET/POST 请求 |
| [lxml](https://lxml.de/) | 高性能 HTML 文档解析 |
| XPath | 精确定位并提取 HTML 元素数据 |
| re（正则表达式） | 数据清洗：年份提取、时长转换、日期格式化 |
| csv | 结构化数据持久化存储 |

## 项目结构

```
movie_top300/
├── main.py              # 程序入口，负责流程编排（抓取 → 保存）
├── scraper.py           # 核心爬虫，包含请求发送、页面解析、数据提取
├── utils.py             # 数据清洗工具（年份、时长、上映时间格式化）
├── config.py            # 配置中心（URL、请求参数、路径、表头字段）
├── requirements.txt     # 项目依赖清单
├── README.md            # 项目文档
└── data/                # 数据存储目录（运行后自动生成）
    └── movie_top300.csv # 抓取结果
```

### 模块职责说明

| 模块 | 职责 | 核心函数 |
|------|------|----------|
| `main.py` | 程序入口，定义执行流程 | `main()`、`save_to_csv()` |
| `scraper.py` | 核心抓取逻辑：请求发送、HTML 解析、字段提取 | `fetch_page()`、`get_movie_detail()`、`scrape_all_pages()` |
| `utils.py` | 数据清洗：将原始文本转为结构化数据 | `clean_year()`、`clean_duration()`、`clean_release_date()` |
| `config.py` | 集中管理所有配置，修改配置无需改动业务代码 | 常量定义 |

## 数据字段说明

每部电影抓取以下 11 个字段：

| 字段 | 类型 | 说明 | 示例 |
|------|------|------|------|
| 电影名 | str | 电影原名 | Inception |
| 年份 | str | 上映年份 | 2010 |
| 上映时间 | str | 标准日期格式 | 2010-07-16 |
| 类型 | str | 逗号分隔的类型列表 | Action, Science Fiction |
| 时长 | int | 分钟数 | 148 |
| 评分 | str | 用户评分（百分制） | 83 |
| 语言 | str | 原始语言 | English |
| 导演 | str | 逗号分隔的导演列表 | Christopher Nolan |
| 作者 | str | 逗号分隔的编剧列表 | Christopher Nolan |
| 宣传语 | str | 电影宣传语 | Your mind is the scene of the crime |
| 简介 | str | 剧情简介 | Dom Cobb is a skilled thief... |

## 数据清洗规则

原始网页数据需要经过正则表达式清洗后才能使用：

| 原始数据 | 清洗规则 | 清洗结果 |
|----------|----------|----------|
| `(2010)` | 去除括号 | `2010` |
| `2h 28m` | 正则提取 h/m 数值，转换为分钟 | `148` |
| `2010-07-16 (US)` | 正则匹配 `YYYY-MM-DD` 格式 | `2010-07-16` |

## 快速开始

### 1. 环境要求

- Python 3.10+
- 网络连接（需访问 themoviedb.org）

### 2. 安装依赖

```bash
cd crawlers/movie_top300
pip install -r requirements.txt
```

### 3. 运行爬虫

```bash
python main.py
```

运行后控制台将输出抓取进度：

```
========================================
TMDB 高分电影 Top300 爬虫 启动
========================================
正在抓取第 1/15 页...
正在抓取第 2/15 页...
...
保存完成：xxx/movie_top300/data/movie_top300.csv，共 300 部电影
爬虫运行结束。
```

完成后数据保存至 `data/movie_top300.csv`。

## 配置说明

所有可配置项集中在 `config.py` 中：

| 配置项 | 说明 | 默认值 |
|--------|------|--------|
| `TOTAL_PAGES` | 抓取页数（每页约 20 部） | `15` |
| `REQUEST_TIMEOUT` | 请求超时时间（秒） | `60` |
| `URL_PAGE1` | 第 1 页榜单 URL | `https://www.themoviedb.org/movie/top-rated` |
| `URL_DISCOVER` | 第 2 页起的 discover 接口 | `https://www.themoviedb.org/discover/movie/items` |
| `OUTPUT_FILE` | 输出文件名 | `movie_top300.csv` |
| `DISCOVER_PARAMS` | discover 接口的请求参数（排序、筛选条件等） | 按评分降序、投票数 ≥ 300 |

如需调整抓取范围，修改 `TOTAL_PAGES` 即可；如需更改排序或筛选条件，修改 `DISCOVER_PARAMS` 中的参数。

## 注意事项

1. **robots 协议**：运行前请先查看 [TMDB robots.txt](https://www.themoviedb.org/robots.txt)，遵守网站的抓取规则
2. **抓取频率**：如需大规模运行，建议在请求之间增加延时（`time.sleep`），避免对目标网站造成压力
3. **XPath 维护**：目标网站更新页面结构后，`scraper.py` 中的 XPath 表达式可能需要相应调整
4. **网络访问**：部分地区访问 TMDB 可能需要配置代理
