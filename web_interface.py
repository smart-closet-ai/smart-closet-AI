import random
from math import isfinite
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import streamlit as st

from weather_api import get_weather
from color_chart import show_color_chart
from database import (
    init_db,
    add_cloth_item,
    get_all_clothes,
    get_color_counts,
)

# 鎖定程式所在資料夾與圖片資料夾路徑
BASE_DIR = Path(__file__).resolve().parent
IMAGES_DIR = BASE_DIR / "images"

# 統一合法選項
TYPE_OPTIONS = {
    "1": "上衣",
    "2": "下著",
    "3": "外套",
    "4": "飾品",
}

# 依衣物大類連動的細分種類對照表
SUB_TYPE_MAP = {
    "1": ["T恤", "短袖", "打底衫", "襯衫", "毛衣", "套裝"],
    "2": ["短褲", "短裙", "長褲", "長裙"],
    "3": ["外套"],
    "4": ["飾品"],
}

# 新增衣物下拉選單（保留白與黑方便標註，色彩分析時會自動歸類為7大色系）
VALID_COLORS = {
    "中性色系":["白", "淺灰", "灰", "深灰", "黑"],
    "大地色系":["米白", "米", "杏", "卡其", "咖啡", "深咖啡"],
    "紅粉色系":["粉紅", "紅", "酒紅"],
    "黃橘色系":["淺黃", "黃", "橘"],
    "綠色系":["綠", "軍綠", "深綠"],
    "藍色系":["淺藍", "藍", "牛仔藍", "深藍"],
    "紫色系":["紫", "深紫"]
}

# 將資料庫中的細分顏色（包含12件預設衣物與舊資料）自動歸併為7大色系
# 使用 color_chart.py 對應鍵名確保正確上色（黑白灰自動對應淺灰色 #CCCCCC）
COLOR_TO_SEVEN_GROUPS = {
    # 1. 中性色系 -> 黑白灰
    "白": "黑白灰", "淺灰": "黑白灰", "灰": "黑白灰", "深灰": "黑白灰", "黑": "黑白灰", "黑白灰": "黑白灰",
    # 2. 大地色系 -> 卡其
    "米白": "卡其", "米": "卡其", "杏": "卡其", "卡其": "卡其", "咖啡": "卡其", "深咖啡": "卡其",
    # 3. 粉紅與紅色系 -> 紅
    "粉": "紅", "粉紅": "紅", "紅": "紅", "酒紅": "紅",
    # 4. 黃色與橘色系 -> 黃
    "淺黃": "黃", "黃": "黃", "橘": "黃",
    # 5. 綠色系 -> 綠
    "綠": "綠", "軍綠": "綠", "深綠": "綠",
    # 6. 藍色系 -> 藍
    "淺藍": "藍", "藍": "藍", "牛仔藍": "藍", "深藍": "藍",
    # 7. 紫色系 -> 紫
    "紫": "紫", "深紫": "紫",
}

VALID_SEASONS = ["春", "夏", "秋", "冬"]

VALID_OCCASIONS = [
    "休閒", "正裝", "運動", "上學",
    "上班", "逛街", "旅遊",
]


def recommend_outfit(temp, occasion, wardrobe):
    """
    依氣溫與場合篩選衣物，回傳推薦組合字典：
    {"top": dict | None, "bottom": dict | None, "outer": dict | None}
    """
    try:
        temp_val = float(temp)
    except (ValueError, TypeError):
        temp_val = 22.0

    occasion_clean = str(occasion).strip()

    if occasion_clean == "運動":
        if temp_val >= 25:
            target_seasons = ["夏"]
            need_outer = False
        elif temp_val >= 18:
            target_seasons = ["春", "夏", "秋"]
            need_outer = False
        else:
            target_seasons = ["秋", "冬"]
            need_outer = True
    elif occasion_clean in ["正裝", "上班"]:
        if temp_val >= 28:
            target_seasons = ["夏", "春"]
            need_outer = False
        elif temp_val >= 19:
            target_seasons = ["春", "秋"]
            need_outer = True
        else:
            target_seasons = ["冬", "秋"]
            need_outer = True
    else:
        if temp_val >= 27:
            target_seasons = ["夏"]
            need_outer = False
        elif temp_val >= 21:
            target_seasons = ["春", "夏"]
            need_outer = False
        elif temp_val >= 16:
            target_seasons = ["秋", "春"]
            need_outer = True
        else:
            target_seasons = ["冬", "秋"]
            need_outer = True

    def pick_by_type(item_type):
        matched = [
            item for item in wardrobe
            if item.get("type") == item_type
            and item.get("season") in target_seasons
            and item.get("occasion") == occasion_clean
        ]
        if not matched:
            matched = [
                item for item in wardrobe
                if item.get("type") == item_type
                and item.get("season") in target_seasons
            ]
        if not matched:
            matched = [item for item in wardrobe if item.get("type") == item_type]

        return random.choice(matched) if matched else None

    return {
        "top": pick_by_type("上衣"),
        "bottom": pick_by_type("下著"),
        "outer": pick_by_type("外套") if need_outer else None,
    }


def format_outfit_summary(result):
    parts = []
    for key, label in [("top", "上衣"), ("bottom", "下著"), ("outer", "外套")]:
        item = result.get(key)
        if item:
            parts.append(f"{item.get('color', '')}色{item.get('sub_type', '')}")
        elif key != "outer":
            parts.append(f"無合適{label}")
    return " + ".join(parts) if parts else "目前衣櫃沒有可搭配的衣物"


def find_image_path(img_name):
    """在 images 資料夾尋找對應圖片"""
    filename = str(img_name or "").strip()
    if not filename:
        return None
    for candidate in [IMAGES_DIR / filename, Path("images") / filename]:
        if candidate.is_file():
            return candidate
    return None


def show_outfit_web(result):
    """在網頁上並排顯示推薦的衣物圖片"""
    items = []
    for key, label in [("top", "上衣"), ("bottom", "下著"), ("outer", "外套")]:
        item = result.get(key)
        if isinstance(item, dict):
            items.append((label, item))

    if not items:
        st.info("沒有可以顯示的衣物圖片喔！")
        return

    cols = st.columns(len(items))
    for idx, (label, item) in enumerate(items):
        with cols[idx]:
            st.markdown(f"**【{label}】{item.get('color', '')}色 {item.get('sub_type', '')}**")
            st.caption(f"季節：{item.get('season', '')} ｜ 場合：{item.get('occasion', '')}")
            img_path = find_image_path(item.get("img", ""))
            if img_path:
                st.image(str(img_path), width=240)
            else:
                st.warning(f"找不到圖片：{item.get('img', '未設定')}")


def add_clothes_ui():
    st.subheader("➕ 新增衣物到衣櫃")

    # 不使用 st.form，讓「衣物大類」切換時能即時連動更新「細分種類」
    col1, col2 = st.columns(2)

    with col1:
        c_type_code = st.selectbox(
            "衣物大類",
            options=list(TYPE_OPTIONS.keys()),
            format_func=lambda k: f"{k}. {TYPE_OPTIONS[k]}",
        )
        clothes = st.selectbox(
            "衣物細分種類",
            options=SUB_TYPE_MAP[c_type_code],
        )
        # 選擇衣物色系
        color_group = st.selectbox(
            "衣物色系",
            options=list(COLOR_GROUP_MAP.keys())
        )
        # 依照色系連動顯示細分顏色
        color = st.selectbox(
            "衣物顏色",
            options=COLOR_GROUP_MAP[color_group]
        )

    with col2:
        season = st.selectbox("適合季節", VALID_SEASONS)
        occasion = st.selectbox("適合場合", VALID_OCCASIONS)
        uploaded_file = st.file_uploader(
            "上傳衣物圖片（選填，支援 jpg / jpeg / png）",
            type=["jpg", "jpeg", "png"],
        )

    if st.button("✅ 存入衣櫃資料庫", type="primary"):
        img_name = ""
        if uploaded_file is not None:
            IMAGES_DIR.mkdir(exist_ok=True)
            img_name = Path(uploaded_file.name).name
            with open(IMAGES_DIR / img_name, "wb") as f:
                f.write(uploaded_file.getbuffer())

        new_id = add_cloth_item(c_type_code, clothes, color, season, occasion, img_name)
        st.success(
            f"✅ 已存入資料庫（編號 #{new_id}）："
            f"【{season}季 - {occasion}場合】的【{color}色{clothes}】"
        )


def recommend_outfit_ui():
    st.subheader("✨ 今日穿搭推薦")

    if "current_temp" not in st.session_state:
        st.session_state["current_temp"] = 22.0

    col1, col2 = st.columns(2)

    with col1:
        use_api = st.radio(
            "氣溫取得方式",
            ["手動輸入氣溫", "自動抓取今天天氣 (OpenWeatherMap)"],
            horizontal=True,
        )

        if use_api == "自動抓取今天天氣 (OpenWeatherMap)":
            if st.button("☁️ 連線 OpenWeatherMap 抓取天氣"):
                try:
                    api_temp = float(get_weather())
                    if not isfinite(api_temp) or not (-50 <= api_temp <= 60):
                        raise ValueError("氣溫超出合理範圍")
                    st.session_state["current_temp"] = api_temp
                    st.success(f"☁️ 天氣取得成功！目前氣溫：{api_temp} °C")
                except Exception:
                    st.warning("⚠️ 天氣取得失敗（請確認 API Key 或網路），請直接手動輸入氣溫。")

        current_temp = st.number_input(
            "現在氣溫 (°C，範圍 -50 至 60)",
            min_value=-50.0,
            max_value=60.0,
            step=0.5,
            key="current_temp",
        )

    with col2:
        occasion = st.selectbox("請問今天要去什麼場合？", VALID_OCCASIONS)

    if st.button("✨ 幫我搭配今日穿搭", type="primary"):
        wardrobe = get_all_clothes()
        result = recommend_outfit(current_temp, occasion, wardrobe)
        summary = format_outfit_summary(result)

        st.success(f"🎉 搭配完成（氣溫 {current_temp}°C ＋ {occasion}場合）！為您推薦：{summary}")
        show_outfit_web(result)


def group_counts_to_seven(counts):
    """將細分顏色統計自動合併為7大色系，避免出現零碎顏色"""
    grouped = {}
    for color, cnt in counts.items():
        group_name = COLOR_TO_SEVEN_GROUPS.get(str(color).strip(), "黑白灰")
        grouped[group_name] = grouped.get(group_name, 0) + cnt
    return grouped


def show_chart_ui():
    st.subheader("📊 衣櫃色彩分析")
    raw_counts = get_color_counts()
    if not raw_counts:
        st.info("目前衣櫃裡還沒有衣物喔！")
        return

    counts = raw_counts

    # 設定中文字型，避免網頁或 Colab 顯示亂碼
    plt.rcParams["font.sans-serif"] = [
        "WenQuanYi Zen Hei", "Microsoft JhengHei", "PingFang TC", "Noto Sans CJK TC", "DejaVu Sans"
    ]
    plt.rcParams["axes.unicode_minus"] = False

    # 不修改 color_chart.py：攔截 plt.show()，直接將原本畫好的圖表顯示在網頁上
    captured_figs = []
    original_show = plt.show

    def _capture_show(*args, **kwargs):
        captured_figs.append(plt.gcf())

    plt.show = _capture_show
    try:
        show_color_chart(counts)
    finally:
        plt.show = original_show

    for fig in captured_figs:
        st.pyplot(fig)
        plt.close(fig)


def main():
    st.set_page_config(
        page_title="智慧衣櫃穿搭推薦系統",
        page_icon="💡",
        layout="wide",
    )
    init_db(seed_if_empty=True)

    st.title("💡 救救穿搭黑洞！告別「衣」問三不知的自動化專屬造型系統 💡")

    tab1, tab2, tab3 = st.tabs([
        "✨ 幫我搭配今日穿搭",
        "➕ 新增衣物到衣櫃",
        "📊 查看我的衣櫃色彩分析",
    ])

    with tab1:
        recommend_outfit_ui()
    with tab2:
        add_clothes_ui()
    with tab3:
        show_chart_ui()


if __name__ == "__main__":
    main()
