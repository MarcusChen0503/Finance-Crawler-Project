import requests # 這是用來發送網路請求的套件

def get_exchange_rate():
    # 這是抓取匯率的範例 API (以美金對台幣為例)
    url = "https://open.er-api.com/v6/latest/USD"
    response = requests.get(url)
    data = response.json()
    
    rate = data['rates']['TWD']
    print(f"💰 目前 1 美金 = {rate} 台幣")

if __name__ == "__main__":
    get_exchange_rate()
# 執行此程式會顯示目前的美金對台幣匯率