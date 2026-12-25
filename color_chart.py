import matplotlib.pyplot as plt
from matplotlib.ticker import MaxNLocator


# 定義衣櫃色彩分析函式
def show_color_chart(counts, show=True):

    # 如果衣櫃內沒有任何衣物，則提醒使用者
    if len(counts) == 0 or sum(counts.values()) == 0:
        print("目前衣櫃內沒有衣物，請先新增衣物！")
        return

    # 建立七大色系與細分顏色的對照字典
    color_groups = {
        "中性色系": ["白", "淺灰", "灰", "深灰", "黑", "黑白灰"],
        "大地色系": ["米白", "米", "杏", "卡其", "咖啡", "深咖啡"],
        "紅粉色系": ["粉", "紅", "酒紅"],
        "黃橘色系": ["淺黃", "黃", "橘"],
        "綠色系": ["綠", "軍綠", "深綠"],
        "藍色系": ["淺藍", "藍", "牛仔藍", "深藍"],
        "紫色系": ["紫", "深紫"]
    }

    # 建立七大色系與代表色碼的對照字典
    color_map = {
        "中性色系": "#CCCCCC",
        "大地色系": "#C3AB7D",
        "紅粉色系": "#D32F2F",
        "黃橘色系": "#F4D03F",
        "綠色系": "#4CAF50",
        "藍色系": "#3269B1",
        "紫色系": "#9370DB"
    }

    # 建立空字典，儲存各色系的衣物數量
    grouped_counts = {}

    # 依序統計各色系的衣物件數
    for group, color_list in color_groups.items():

        grouped_counts[group] = 0

        for color in color_list:
            grouped_counts[group] += counts.get(color, 0)

    # 取出色系名稱
    labels = list(grouped_counts.keys())

    # 取出各色系的衣物數量
    sizes = list(grouped_counts.values())

    # 建立空串列，用來儲存色碼
    colors = []

    # 逐一取得各色系對應的色碼
    for group in labels:
        colors.append(color_map[group])

    # 計算衣物總數
    total = sum(counts.values())

    # 建立圖表物件並設定圖表大小
    fig, ax = plt.subplots(figsize=(10, 5))

    # 繪製水平長條圖
    ax.barh(
        labels,
        sizes,
        color=colors,
        edgecolor="gray",
        height=0.6
    )

    # 如果色系的衣物件數為 0，則顯示數字 0
    for i in range(len(sizes)):
        if sizes[i] == 0:
            ax.annotate(
                "0",
                xy=(0, i),
                xytext=(5, 0),
                textcoords="offset points",
                va="center",
                color="gray"
            )

    # 反轉 Y 軸，使色系依照設定順序由上至下排列
    ax.invert_yaxis()

    # 設定圖表標題
    title = f"我的衣櫃色系分布（共 {total} 件衣物）"

    # 若有無法歸類的舊資料，顯示未分類件數
    unknown_count = total - sum(sizes)

    if unknown_count > 0:
        title += f"\n其中 {unknown_count} 件尚未分類"

    ax.set_title(title)

    # 設定 X 軸名稱
    ax.set_xlabel("衣物件數")

    # 設定 X 軸範圍
    ax.set_xlim(0, max(1, max(sizes)) * 1.1)

    # 設定 X 軸刻度只顯示整數
    ax.xaxis.set_major_locator(MaxNLocator(integer=True))

    # 加入 X 軸的淺灰色垂直格線
    ax.grid(axis="x", linestyle="--", alpha=0.3)

    # 將格線置於長條圖後方
    ax.set_axisbelow(True)

    # 自動調整圖表版面
    fig.tight_layout()

    # 終端機版本直接顯示圖表
    if show:
        plt.show()

    # 回傳圖表物件
    return fig
