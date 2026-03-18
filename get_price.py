# 실시간 가격 조회용

from py_clob_client.client import ClobClient

def get_market_detail(condition_id):
    client = ClobClient("https://clob.polymarket.com")
    
    # 시장의 상세 가격(호가창) 가져오기
    orderbook = client.get_orderbook(condition_id)
    
    # 가장 저렴한 판매가(Ask)와 가장 높은 구매가(Bid) 추출
    best_ask = orderbook.asks[0].price if orderbook.asks else "N/A"
    best_bid = orderbook.bids[0].price if orderbook.bids else "N/A"
    
    return {
        "market": condition_id,
        "buy_price": best_ask,  # 우리가 살 수 있는 가격
        "sell_price": best_bid   # 우리가 팔 수 있는 가격
    }

if __name__ == "__main__":
    # 예시 ID: 2026 월드컵 관련 혹은 현재 핫한 시장 ID
    # 실제 ID는 아까 test.py에서 나온 결과 중 하나를 복사해서 넣어보세요!
    target_id = "0x..." 
    print(get_market_detail(target_id))