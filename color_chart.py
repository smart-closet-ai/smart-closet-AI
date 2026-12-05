import matplotlib.pyplot as plt
import time

# 定義衣櫃色彩分析函式
def show_color_chart(counts):

    # 如果衣櫃內沒有任何衣物，則提醒使用者
    if len(counts) == 0 or sum(counts.values()) == 0:
        print("目前衣櫃內沒有衣物，請先新增衣物！")
        return

    # 取出衣物顏色名稱
    labels = list(counts.keys())

    # 取出各顏色的衣物數量
    sizes = list(counts.values())

    # 建立衣物顏色與色碼的對照字典
    color_map = {
        "黑": "#000000",
        "白": "#FFFFFF",
        "米白": "#F4EBD6",
        "灰": "#A0A0A0",
        "淺灰": "#D3D3D3",
        "深灰": "#656565",
        "紅": "#D32F2F",
        "酒紅": "#800020",
        "橘": "#F28C28",
        "黃": "#F4D03F",
        "淺黃": "#FFF4B0",
        "綠": "#4CAF50",
        "深綠": "#205C40",
        "軍綠": "#6B7045",
        "藍": "#3269B1",
        "淺藍": "#A7D0E9",
        "深藍": "#19376D",
        "牛仔藍": "#466484",
        "紫": "#9370DB",
        "深紫": "#59316B",
        "粉": "#F4A6C1",
        "粉紅": "#F4A6C1",
        "咖啡": "#795548",
        "深咖啡": "#4E342E",
        "卡其": "#C3AB7D",
        "米": "#E8DCC4",
        "杏": "#EED5B7"
    }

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

    # 建立空串列，用來儲存新的標籤
    new_labels = []

    # 將顏色名稱及衣物數量組合
    for i in range(len(labels)):
        new_label = f"{labels[i]}（{sizes[i]} 件）"
        new_labels.append(new_label)

    # 設定圖表大小
    plt.figure(figsize=(7, 7))

    # 繪製圓餅圖
    wedges, texts, autotexts = plt.pie(
        sizes,
        labels=new_labels,
        colors=colors,
        autopct="%1.1f%%",
        wedgeprops={"edgecolor": "gray"}
    )

    # 建立需要使用白色百分比文字的深色衣物清單
    dark_colors = [
        "黑", "深灰", "紅", "酒紅",
        "深綠", "軍綠", "藍", "深藍",
        "牛仔藍", "深紫", "咖啡", "深咖啡"
    ]

    # 依照衣物顏色調整百分比文字
    for i in range(len(labels)):
        if labels[i] in dark_colors:
            autotexts[i].set_color("white")
        else:
            autotexts[i].set_color("black")

    # 設定圖表標題
    plt.title(f"我的衣櫃色彩分布（共 {total} 件衣物）")

    # 顯示圓餅圖
    plt.show()

    # 預留輸出介面更新時間
    time.sleep(1)
