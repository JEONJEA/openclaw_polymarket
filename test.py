from py_clob_client.client import ClobClient

def run_test():
    host = "https://clob.polymarket.com"
    client = ClobClient(host)
    
    print("--- Polymarket 연결 테스트 ---")
    
    # 1. 서버 상태 확인
    try:
        status = client.get_ok()
        print(f"서버 연결 상태: {status}")
        
        # 2. 시장 데이터 가져와보기
        markets = client.get_markets()
        if markets:
            print(f"\n성공! 현재 {len(markets)}개의 시장 데이터를 가져왔습니다.")
            print(f"첫 번째 시장: {markets[0].get('question')}")
    except Exception as e:
        print(f"에러 발생: {e}")

if __name__ == "__main__":
    run_test()