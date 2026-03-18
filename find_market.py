# 시장 검색용

from py_clob_client.client import ClobClient

def find(keyword):
    # API 연결
    client = ClobClient("https://clob.polymarket.com")
    
    print(f"🔍 '{keyword}' 관련 시장을 검색 중입니다...")
    
    try:
        # 시장 데이터 가져오기
        markets = client.get_markets()
        
        # 만약 데이터가 없으면 종료
        if not markets:
            print("데이터를 가져오지 못했습니다.")
            return

        found_count = 0
        print(f"\n{'질문 내용':<60} | {'시장 ID'}")
        print("-" * 100)

        for m in markets:
            # m이 사전(dict) 형식인 경우에만 검색 진행
            if isinstance(m, dict):
                question = m.get('question', '')
                condition_id = m.get('condition_id', 'N/A')
                
                # 키워드가 질문에 포함되어 있는지 확인 (대소문자 구분 없이)
                if keyword.lower() in question.lower():
                    print(f"{question[:58]:<60} | {condition_id}")
                    found_count += 1
            
            # 만약 m이 그냥 문자열(ID)인 경우, 상세 정보를 다시 조회해야 함
            elif isinstance(m, str):
                # 문자열 자체가 키워드와 일치하는지 확인 (이 경우는 드묾)
                if keyword.lower() in m.lower():
                    print(f"ID 검색 결과: {m}")
                    found_count += 1

        if found_count == 0:
            print(f"❌ '{keyword}'와 일치하는 활성 시장을 찾지 못했습니다.")
        else:
            print(f"\n✅ 총 {found_count}개의 시장을 찾았습니다.")

    except Exception as e:
        print(f"❌ 에러 발생: {e}")

if __name__ == "__main__":
    import sys
    # 실행 시 인자가 있으면 그 단어로 검색, 없으면 기본값 'BTC'
    search_term = sys.argv[1] if len(sys.argv) > 1 else "BTC"
    find(search_term)