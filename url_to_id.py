# 주소 해석

import requests

def get_id_from_url(url):
    # URL에서 마지막 숫자(slug) 추출
    slug = url.split('-')[-1]
    print(f"🔎 슬러그 '{slug}'로 시장 정보를 조회합니다...")
    
    # Polymarket Gamma API (웹사이트용 API) 사용
    api_url = f"https://gamma-api.polymarket.com/events?slug={slug}"
    
    try:
        response = requests.get(api_url)
        data = response.json()
        
        if data and len(data) > 0:
            market = data[0]['markets'][0]
            print(f"\n✅ 시장을 찾았습니다!")
            print(f"질문: {market['question']}")
            print(f"시장 ID (Condition ID): {market['condition_id']}")
        else:
            print("❌ 해당 URL로 시장 정보를 찾을 수 없습니다.")
    except Exception as e:
        print(f"❌ 에러 발생: {e}")

if __name__ == "__main__":
    import sys
    target_url = sys.argv[1] if len(sys.argv) > 1 else "https://polymarket.com/event/btc-updown-5m-1773829200"
    get_id_from_url(target_url)