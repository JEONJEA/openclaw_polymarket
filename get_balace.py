# 잔고 조회
import os
from dotenv import load_dotenv
from py_clob_client.client import ClobClient
from py_clob_client.constants import POLYGON
from py_clob_client.clob_types import ApiCreds

load_dotenv()

def main():
    client = ClobClient(os.getenv("https://clob.polymarket.com"), key=os.getenv("POLY_PRIVATE_KEY"), chain_id=POLYGON)
    client.set_api_creds(ApiCreds(os.getenv("POLY_API_KEY"), os.getenv("POLY_API_SECRET"), os.getenv("POLY_API_PASSPHRASE")))

    # 메인 지갑의 자산 정보 조회
    balance = client.get_collateral_balance()
    print(f"현재 가용 잔고: ${float(balance) / 10**6:.2f} USDC")

if __name__ == "__main__":
    main()