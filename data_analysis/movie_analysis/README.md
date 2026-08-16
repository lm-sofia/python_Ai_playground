# TMDB Top300 电影数据分析

基于 Pandas 和 Matplotlib 对 TMDB 高分电影 Top300 数据进行统计分析与可视化，生成 4 张统计图表，帮助直观了解电影榜单的数据特征。

## 项目简介

本项目读取爬虫项目产出的 `movie_top300.csv` 数据文件，使用 Pandas 完成数据加载、过滤和分组统计，使用 Matplotlib 绘制 2x2 布局的统计图表，涵盖以下 4 个分析维度：

| 图表 | 类型 | 分析内容 |
|------|------|----------|
| 图表1 | 折线图 | 每年上映电影数量的变化趋势 |
| 图表2 | 柱状图 | 不同语言电影的数量分布 |
| 图表3 | 柱状图 | 不同类型电影的数量分布 |
| 图表4 | 饼状图 | 各评分的占比分布（小比例合并为"其他"） |

最终将图表保存为 PNG 图片并弹窗展示。

## 技术栈

| 技术 | 用途 |
|------|------|
| Python 3.12 | 开发语言 |
| [Pandas](https://pandas.pydata.org/) | 数据加载、过滤、分组统计 |
| [Matplotlib](https://matplotlib.org/) | 数据可视化，绘制折线图/柱状图/饼状图 |

## 项目结构

```
movie_analysis/
├── main.py              # 程序入口，负责流程编排（加载 → 绘图 → 保存）
├── charts.py            # 图表绘制模块（4 张图表的绘制函数 + 中文电影过滤）
├── data_loader.py       # 数据加载模块（CSV 读取）
├── config.py            # 配置中心（路径、列定义、画布参数、阈值）
├── requirements.txt     # 项目依赖清单
├── README.md            # 项目文档
├── test_analysis.ipynb  # 测试笔记本（开发阶段的调试与验证记录）
└── data/                # 数据目录
    ├── movie_top300.csv # 输入数据（来自爬虫项目）
    └── movie_top300.png # 输出图表（运行后生成）
```

### 模块职责说明

| 模块 | 职责 | 核心函数 |
|------|------|----------|
| `main.py` | 程序入口，串联加载→绘图→保存流程 | `main()` |
| `charts.py` | 图表绘制：画布创建、4 种图表绑定到子图 | `create_figure()`、`plot_yearly_trend()`、`plot_language_distribution()`、`plot_type_distribution()`、`plot_score_distribution()` |
| `data_loader.py` | 数据加载：从 CSV 读取指定列 | `load_data()` |
| `config.py` | 集中管理路径、列定义、画布参数、评分合并阈值 | 常量定义 |

## 分析流程

```
movie_top300.csv
       │
       ▼
  load_data()          ← 读取 7 列数据，年份转为 Int64
       │
       ▼
  create_figure()      ← 创建 2×2 画布（20×10，dpi=100）
       │
       ├── plot_yearly_trend()         → 折线图：按年份分组统计电影数量
       ├── plot_language_distribution() → 柱状图：过滤中文电影后按语言分组
       ├── plot_type_distribution()     → 柱状图：过滤中文电影后按类型分组
       └── plot_score_distribution()    → 饼状图：各评分占比，<2% 合并为"其他"
       │
       ▼
  savefig() + show()   ← 保存 PNG 并弹窗展示
```

## 快速开始

### 1. 环境要求

- Python 3.10+
- 已安装中文字体（SimHei），用于图表中文显示

### 2. 安装依赖

```bash
cd data_analysis/movie_analysis
pip install -r requirements.txt
```

### 3. 准备数据

将爬虫项目（`crawlers/movie_top300`）运行后产出的 `movie_top300.csv` 放入 `data/` 目录。

### 4. 运行分析

```bash
python main.py
```

运行后控制台将输出进度信息，图表保存至 `data/movie_top300.png` 并弹窗展示。

## 配置说明

所有可配置项集中在 `config.py` 中：

| 配置项 | 说明 | 默认值 |
|--------|------|--------|
| `INPUT_FILE` | 输入 CSV 文件路径 | `data/movie_top300.csv` |
| `OUTPUT_IMAGE` | 输出图片路径 | `data/movie_top300.png` |
| `USE_COLUMNS` | 读取 CSV 时加载的列 | 电影名、年份、上映时间、类型、时长、评分、语言 |
| `FIG_SIZE` | 画布尺寸 | `(20, 10)` |
| `FIG_DPI` | 图像清晰度 | `100` |
| `FONT_FAMILY` | 中文显示字体 | `SimHei` |
| `SCORE_MERGE_THRESHOLD` | 评分饼图合并阈值（占比低于此值合并为"其他"） | `0.02`（2%） |

## 注意事项

1. **数据来源**：本项目依赖爬虫项目（`crawlers/movie_top300`）产出的 `movie_top300.csv`，需先运行爬虫获取数据
2. **中文字体**：图表使用 SimHei（黑体）显示中文，如系统无此字体需修改 `config.py` 中的 `FONT_FAMILY`
3. **数据列依赖**：如 CSV 列名发生变化，需同步修改 `config.py` 中的 `USE_COLUMNS`
