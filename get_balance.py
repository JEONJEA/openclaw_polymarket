import os
from dotenv import load_dotenv
from py_clob_client.client import ClobClient
from py_clob_client.constants import POLYGON
# 최신 버전에서 필요한 타입들을 가져옵니다.
from py_clob_client.clob_types import ApiCreds, BalanceAllowanceParams, AssetType

# 1. 환경 변수 로드
load_dotenv()

def main():
    host = "https://clob.polymarket.com"
    p_key = os.getenv("POLY_PRIVATE_KEY")
    a_key = os.getenv("POLY_API_KEY")
    a_secret = os.getenv("POLY_API_SECRET")
    a_pass = os.getenv("POLY_API_PASSPHRASE")

    # 2. 클라이언트 초기화
    # 2026년 버전은 초기화 시점에 signature_type을 명시하는 것이 권장됩니다.
    # 보통 폴리마켓 웹사이트 사용자는 1(Proxy), 개인 지갑 사용자는 0(EOA)입니다.
    client = ClobClient(host, key=p_key, chain_id=POLYGON, signature_type=1)
    creds = ApiCreds(api_key=a_key, api_secret=a_secret, api_passphrase=a_pass)
    client.set_api_creds(creds)

    try:
        # 3. 최신 방식: get_balance_allowance 사용
        # 'COLLATERAL'은 폴리마켓의 기본 화폐인 USDC를 의미합니다.
        params = BalanceAllowanceParams(asset_type=AssetType.COLLATERAL)
        res = client.get_balance_allowance(params=params)
        
        # 결과에서 balance 값을 가져와서 1,000,000으로 나눕니다.
        raw_balance = res.get("balance", "0")
        balance = float(raw_balance) / 1_000_000

        print(f"💰 현재 폴리마켓 가용 잔고: {balance:.2f} USDC")

    except AttributeError:
        # 혹시라도 라이브러리 버전이 다시 바뀌었을 경우를 대비한 디버깅 코드
        print("❌ 현재 버전의 ClobClient에는 해당 함수가 없습니다. 사용 가능한 함수 목록:")
        print([m for m in dir(client) if not m.startswith('_')])
    except Exception as e:
        print(f"❌ 잔고 조회 중 오류 발생: {e}")

if __name__ == "__main__":
    main()