# Weather CLI

간단한 명령줄 날씨 조회 프로그램입니다. 도시 이름을 입력하면 현재 날씨, 온도, 습도를 알려줍니다.

## Features
- 도시 이름으로 실시간 날씨 조회
- 온도(°C), 날씨 상태, 습도 확인
- 존재하지 않는 도시 입력 시 에러 처리

## Tech Stack
- Python
- [OpenWeatherMap API](https://openweathermap.org/api) (Geocoding + Current Weather)

## Setup

1. 저장소 클론

```bash
git clone <repo-url>
cd Weather_Project
```

2. 가상환경 생성 및 활성화

```bash
python -m venv venv
venv\Scripts\activate      # Windows
source venv/bin/activate   # Mac/Linux
```

3. 패키지 설치

```bash
pip install -r requirements.txt
```

4. API 키 설정

[OpenWeatherMap](https://openweathermap.org/api)에서 무료 API 키를 발급받은 후, 프로젝트 루트에 `.env` 파일을 만들고 아래와 같이 작성합니다.

```
OPENWEATHER_API_KEY=your_api_key_here
```

## Usage

```bash
python main.py
```

실행 후 안내에 따라 도시 이름을 입력하면 됩니다.

## Project Structure

```
Weather_Project/
├── main.py          # 실행 흐름
├── weather_api.py   # API 호출 로직
├── controller.py    # 데이터 가공 및 출력
├── requirements.txt
└── .env             # API 키 (git에 포함되지 않음)
```
