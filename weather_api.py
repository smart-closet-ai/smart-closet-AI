import os
import requests

def get_weather():
    # 從 GitHub Actions 讀取 API Key
    api_key = os.getenv("OPENWEATHER_API_KEY")

    if not api_key:
        print("找不到 API Key，請確認設定")
        return None

    # 台北市座標
    url = "https://api.openweathermap.org/data/2.5/weather"

    params = {
        "lat": 25.0330,
        "lon": 121.5654,
        "appid": api_key,
        "units": "metric",
        "lang": "zh_tw"
    }

    try:
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()

        data = response.json()

        temperature = data["main"]["temp"]
        description = data["weather"][0]["description"]

        print("目前天氣：", description)
        print("目前氣溫：", temperature, "°C")

        return temperature

    except requests.exceptions.RequestException as e:
        print("天氣資料取得失敗：", e)
        return None

if __name__ == "__main__":
    get_weather()

