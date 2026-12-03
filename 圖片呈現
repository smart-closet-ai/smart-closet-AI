import os
from PIL import Image


def show_outfit(outfit_list):
#    把推薦的衣服清單（裡面是字典或檔名）一張一張打開顯示
    if len(outfit_list) == 0:
        print("沒有可以顯示的衣服圖片喔！")
        return

    for item in outfit_list:
        # 1. 取得圖片檔名（如果傳進來的是資料庫的字典，就拿 'img' 欄位）
        if type(item) == dict:
            filename = item["img"]
        else:
            filename = item

        # 如果這件衣服沒有填圖片檔名，就跳過
        if filename == "":
            continue

        # 2. 組合路徑，去 images 資料夾找圖片
        path = "images/" + filename

        # 3. 檢查圖片存不存在，存在就打開顯示
        if os.path.exists(path):
            img = Image.open(path)
            img.show()
        else:
            print("⚠️ 找不到圖片：", path)
