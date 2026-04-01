import os
import sys
from dotenv import load_dotenv
from py_clob_client.client import ClobClient
from py_clob_client.constants import POLYGON
from py_clob_client.clob_types import ApiCreds

# 1. 환경 변수 로드 (.env에서 키 가져오기)
load_dotenv()

def get_my_usdc_balance():
    host = "https://clob.polymarket.com"
    p_key = os.getenv("POLY_PRIVATE_KEY")
    a_key = os.getenv("POLY_API_KEY")
    a_secret = os.getenv("POLY_API_SECRET")
    a_pass = os.getenv("POLY_API_PASSPHRASE")

    # 2. 클라이언트 초기화
    client = ClobClient(host, key=p_key, chain_id=POLYGON)
    creds = ApiCreds(api_key=a_key, api_secret=a_secret, api_passphrase=a_pass)
    client.set_api_creds(creds)

    try:
        # 3. 폴리마켓 계정의 USDC 잔고 조회
        # Polymarket은 내부적으로 자산을 관리하므로 get_collateral_balance를 사용합니다.
        balance = client.get_collateral_balance()
        
        # 잔고는 최소 단위(6자리 소수점)로 나오므로 1,000,000으로 나눠줍니다.
        actual_balance = float(balance) / 1_000_000
        
        print(f"💰 현재 폴리마켓 지갑 잔고: {actual_balance:.2f} USDC")
        
    except Exception as e:
        print(f"❌ 잔고 조회 실패: {e}")

if __name__ == "__main__":
    get_my_usdc_balance()