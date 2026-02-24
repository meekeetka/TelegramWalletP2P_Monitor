import requests
import os
import time


from config import (          
    API_KEY, CRYPTO, FIAT, MIN_AMOUNT,MAX_AMOUNT, REFRESH_SECONDS
)



def fetch_prices(side, pageSize=1000, minAmount=MIN_AMOUNT, maxAmount=MAX_AMOUNT):

    url = "https://p2p.walletbot.me/p2p/integration-api/v1/item/online"
    headers = {
        "X-API-Key": API_KEY,
        "Content-Type": "application/json"
    }
    payload = {
        "cryptoCurrency": CRYPTO,
        "fiatCurrency": FIAT,
        "side": side,
        "page": 1,
        "pageSize": pageSize
    }
    try:
        response = requests.post(url, headers=headers, json=payload)
        response.raise_for_status()
        data = response.json().get('data', [])
        return [(float(i['price']), i['minAmount'], i['maxAmount'], i['payments']) 
                for i in data 
                if float(i['minAmount']) >= minAmount and 
                   float(i['maxAmount']) <= maxAmount]
    except Exception as e :
        print(f"Ошибка при получении {side}: {e}")
        return []
    




def display_dashboard(n=3):
    while True:
        
        os.system('cls' if os.name == 'nt' else 'clear')
        
        buy_orders = fetch_prices('BUY')
        sell_orders = fetch_prices('SELL')

        print("=== P2P DASHBOARD (USDT/UAH) ===")
        
        if buy_orders and sell_orders:
            buy_orders.sort(key=lambda x: x[0], reverse=True)   
            sell_orders.sort(key=lambda x: x[0])
            
            
            spread = buy_orders[0][0] - sell_orders[0][0] 
            spread_percent = (spread / buy_orders[0][0]) * 100

            print(f"Лучшая цена продажи по рынку (BUY_ORDER):  {buy_orders[0][0]:.2f} UAH")
            print(f"Лучшая цена покупки по рынку (SELL_ORDER): {sell_orders[0][0]:.2f} UAH")
            print(f"Разница (Spread):{spread:.2f} UAH ({spread_percent:.2f}%)")
            print("-" * 30)
            print(f'Параметры: минимальный лимит - {MIN_AMOUNT}, максимальный лимит - {MAX_AMOUNT}, частота обновлений - {REFRESH_SECONDS} сек.')
            
            print(f"Топ-{n} ордера на покупку:(Всего ордеров по заданным параметрам:{len(buy_orders)})")
            for p in buy_orders[:n]:
                print(f" Цена: {p[0]} | Лимиты: {p[1]}-{p[2]}")
            print(f"Топ-{n} ордера на продажу:(Всего ордеров по заданным параметрам:{len(sell_orders)})")
            for p in sell_orders[:n]:
                print(f" Цена: {p[0]} | Лимиты: {p[1]}-{p[2]}")
        else:
            print("Не удалось получить данные...Измените параметры или попробуйте снова" )

        print(f"\nОбновление через {REFRESH_SECONDS} секунд... (Ctrl+C для выхода)")
        time.sleep(REFRESH_SECONDS)

if __name__ == "__main__":
    
    display_dashboard()
