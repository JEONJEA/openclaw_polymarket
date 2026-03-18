🦞 Polymarket Autopilot with OpenClaw
이 프로젝트는 OpenClaw AI 에이전트를 활용하여 탈중앙화 예측 시장인 Polymarket에서 실시간 데이터를 모니터링하고, 자동화된 매매 전략을 수행하는 인공지능 트레이딩 봇입니다.

🛠️ 개발 환경 가이드 (Quick Start)
WSL(우분투) 환경에서 프로젝트를 시작할 때마다 아래 명령어를 사용합니다.

1. 가상 환경 활성화
시스템 환경과 분리된 독립적인 파이썬 환경을 실행합니다.

Bash
# 프로젝트 폴더로 이동
`cd ~/poly-bot

# 가상 환경 활성화
source venv/bin/activate
-------------------------------------------------------------------
2. 주요 의존성 패키지
현재 설치된 핵심 라이브러리입니다.

py-clob-client: Polymarket CLOB API 연동을 위한 공식 SDK

python-dotenv: API 키 보안 관리를 위한 환경 변수 로더

🚀 프로젝트 소개
목표
사용자가 일일이 시장을 감시하지 않아도, AI 에이전트가 밤낮으로 시장 데이터와 외부 뉴스(Web Search)를 분석하여 최적의 매수/매도 타이밍을 결정하고 실행합니다.

핵심 아키텍처
Monitoring: Python 스크립트가 Polymarket API를 통해 실시간 호가(Orderbook) 수집.

Analysis: OpenClaw가 수집된 데이터와 최신 뉴스 소식을 결합하여 시장 예측.

Execution: AI의 판단에 따라 자동으로 주문(Buy/Sell) 생성 및 실행.

📈 현재 진행 상황 (Milestones)
[x] WSL 및 가상 환경 구축: Ubuntu 24.04 + Python venv 설정 완료.

[x] API 연동 테스트: test.py를 통해 Polymarket 서버 연결 및 시장 데이터 수집 성공.

[x] 형상 관리: GitHub 리포지토리 생성 및 PAT(토큰) 기반 푸시 설정 완료.

[ ] OpenClaw 스킬 등록: 파이썬 스크립트를 OpenClaw 도구로 연결 (진행 예정).

[ ] 매매 로직 구현: 실제 주문 생성을 위한 API Key 연동 및 주문 함수 작성.

📂 파일 구조
venv/: 파이썬 가상 환경 실행 파일 및 라이브러리

test.py: Polymarket 연결 상태 및 시장 목록 조회 테스트용 스크립트

.env: (보안 주의) API 키 및 Private Key 저장용 파일

skill.json: OpenClaw와 파이썬 봇을 연결하는 인터페이스 정의서
-------------------------------------------------------------------
🖥️ 실행 가이드 (How to Run)
프로젝트 세팅이 완료되었다면, 아래 순서대로 봇을 깨우고 명령을 내릴 수 있습니다.

1. 엔진 가동: OpenClaw Gateway 실행
우선 로컬(Ubuntu) 환경의 파이썬 스크립트들과 AI 에이전트(OpenClaw)를 연결해 주는 게이트웨이를 실행해야 합니다.

Bash
# 1. 프로젝트 폴더 이동 및 가상환경 활성화
`cd ~/poly-bot
`source venv/bin/activate

# 2. OpenClaw 게이트웨이 시작
# 이 명령어를 입력하면 로컬 스킬(Python 파일들)이 에이전트와 동기화됩니다.
`openclaw gate
터미널에 Gateway is running... 메시지가 뜨면 엔진이 정상적으로 가동된 것입니다.

2. 작전 지시: 디스코드(Discord) 인터페이스
엔진이 돌아가고 있다면, 이제 복잡한 코드 대신 디스코드 채널에서 일상적인 언어로 대화하며 봇을 조종합니다.

명령 방법: 디스코드 채널에서 봇(@JeonOpenclaw)을 태그하고 원하는 내용을 말합니다.

주요 명령어 예시:

시장 탐색: @JeonOpenclaw 지금 폴리마켓에서 가장 거래량 많은 정치 시장 3개만 분석해줘.

가격 조회: @JeonOpenclaw 이 주소(URL) 시장의 YES 확률이랑 호가 스프레드가 어때?

잔고 확인: @JeonOpenclaw 내 폴리마켓 지갑에 지금 잔고가 얼마나 남아있어?

3. 모니터링 및 로그
오픈클로가 답변을 생성하는 동안, 우분투 터미널(Gateway)에서는 어떤 파이썬 파일(get_price.py 등)이 실행되고 있는지 실시간 로그를 확인할 수 있습니다.

에러가 발생하면 터미널 로그를 보고 즉시 디버깅이 가능합니다.

💡 팁: 백그라운드 실행 (선택 사항)
터미널을 꺼도 봇이 계속 작동하게 하고 싶다면 screen이나 tmux를 활용하는 것을 권장합니다.

Bash
# screen 세션 생성
screen -S polybot
openclaw gate
# (이후 Ctrl+A, D를 눌러 세션에서 나오기)
