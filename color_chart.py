import matplotlib.pyplot as plt
from matplotlib.ticker import MaxNLocator
import time

# 定義衣櫃色彩分析函式
def show_color_chart(counts):

    # 如果衣櫃內沒有任何衣物，則提醒使用者
    if len(counts) == 0 or sum(counts.values()) == 0:
        print("目前衣櫃內沒有衣物，請先新增衣物！")
        return

    # 建立衣物顏色與色碼的對照字典
    # 同一色系內依照由淺至深排列
    color_map = {
        # 中性色系
        "白": "#FFFFFF",
        "淺灰": "#D3D3D3",
        "灰": "#A0A0A0",
        "深灰": "#656565",
        "黑": "#000000",

        # 大地色系
        "米白": "#F4EBD6",
        "米": "#E8DCC4",
        "杏": "#EED5B7",
        "卡其": "#C3AB7D",
        "咖啡": "#795548",
        "深咖啡": "#4E342E",

        # 粉紅與紅色系
        "粉": "#F4A6C1",
        "粉紅": "#F4A6C1",
        "紅": "#D32F2F",
        "酒紅": "#800020",

        # 黃色與橘色系
        "淺黃": "#FFF4B0",
        "黃": "#F4D03F",
        "橘": "#F28C28",

        # 綠色系
        "綠": "#4CAF50",
        "軍綠": "#6B7045",
        "深綠": "#205C40",

        # 藍色系
        "淺藍": "#A7D0E9",
        "藍": "#3269B1",
        "牛仔藍": "#466484",
        "深藍": "#19376D",

        # 紫色系
        "紫": "#9370DB",
        "深紫": "#59316B"
    }

    # 建立空字典，用來儲存排序後的顏色及數量
    sorted_counts = {}

    # 依照color_map中的顏色順序逐一檢查
    for color in color_map:
        if color in counts:
            sorted_counts[color] = counts[color]

    # 若有未定義在color_map中的顏色，放到最後
    for color in counts:
        if color not in sorted_counts:
            sorted_counts[color] = counts[color]

    # 取出排序後的衣物顏色名稱
    labels = list(sorted_counts.keys())

    # 取出排序後的各顏色衣物數量
    sizes = list(sorted_counts.values())

    # 建立空串列，用來儲存色碼
    colors = []

    # 逐一取得衣物對應的色碼
    for color in labels:
        if color in color_map:
            colors.append(color_map[color])
        else:
            colors.append("#CCCCCC")

    # 計算衣物總數
    total = sum(sizes)

    # 設定圖表大小
    plt.figure(figsize=(10, 5))

    # 繪製水平長條圖
    plt.barh(
        labels,
        sizes,
        color=colors,
        edgecolor="gray"
    )

    # 反轉Y軸，使顏色按照設定順序由上至下排列
    plt.gca().invert_yaxis()

    # 設定圖表標題
    plt.title(f"我的衣櫃色彩分布（共 {total} 件衣物）")

    # 設定X軸名稱
    plt.xlabel("衣物件數")

    # 設定X軸刻度只顯示整數
    plt.gca().xaxis.set_major_locator(MaxNLocator(integer=True))

    # 加入X軸的淺灰色垂直格線
    plt.grid(axis="x", linestyle="--", alpha=0.3)

    # 將格線置於長條圖後方
    plt.gca().set_axisbelow(True)

    # 自動調整圖表版面
    plt.tight_layout()

    # 顯示水平長條圖
    plt.show()

    # 預留輸出介面更新時間
    time.sleep(1)
 
