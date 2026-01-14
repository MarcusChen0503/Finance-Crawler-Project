import requests # 這是用來發送網路請求的套件
import datetime

def get_exchange_rate():
    try:
        url = "https://open.er-api.com/v6/latest/USD"
        response = requests.get(url)
        data = response.json()
        return data ['rates']['TWD']
    except Exception as e:
        print(f"匯率抓取失敗: {e}")
        return None
    
def save_expense(amount_usd,amount_twd,category):
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    log_entry = f"{timestamp}, {amount_usd}, {amount_twd}, {category}\n"
    with open("expenses.txt", "a", encoding="utf-8") as f:
        f.write(log_entry)
    print("✅ 紀錄已成功儲存至 expenses.txt")

def main():
    print("--- 歡迎使用 Python 智慧理財助手 ---")
    rate = get_exchange_rate()
    
    if rate:
        print(f"📢 當前匯率：1 USD = {rate} TWD")
        
        # 讓使用者輸入
        category = input("請輸入消費項目 (例如: 訂閱軟體): ")
        amount_usd = float(input("請輸入美金金額: "))
        
        # 計算
        amount_twd = amount_usd * rate
        print(f"💰 換算成台幣約為: {amount_twd:.2f} 元")
        
        # 儲存
        save_expense(amount_usd, amount_twd, category)
    else:
        print("無法取得匯率，請檢查網路連線。")

if __name__ == "__main__":
    main()