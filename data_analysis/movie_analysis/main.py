"""
TMDB Top300 电影数据分析 - 程序入口
运行方式：python main.py
"""
import matplotlib.pyplot as plt

from config import OUTPUT_IMAGE
from data_loader import load_data
from charts import create_figure, plot_language_distribution, plot_score_distribution, plot_type_distribution, plot_yearly_trend


def main():
    print("=" * 40)
    print("TMDB Top300 电影数据分析 启动")
    print("=" * 40)

    # 1. 加载数据
    print("正在加载数据...")
    data = load_data()
    print(f"数据加载完成，共 {len(data)} 条记录。")

    # 2. 创建画布
    fig, axes = create_figure()

    # 3. 绘制 4 张统计图表
    print("正在生成图表...")
    plot_yearly_trend(data, axes[0][0])        # 每年上映电影数量折线图
    plot_language_distribution(data, axes[0][1])  # 不同语言电影数量柱状图
    plot_type_distribution(data, axes[1][0])    # 不同类型电影数量柱状图
    plot_score_distribution(data, axes[1][1])   # 电影评分比例饼状图

    # 4. 保存并显示
    plt.savefig(OUTPUT_IMAGE)
    print(f"图表已保存至：{OUTPUT_IMAGE}")
    plt.show()

    print("分析完成。")


if __name__ == '__main__':
    main()
