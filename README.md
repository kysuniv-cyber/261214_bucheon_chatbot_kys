# 🐶 멍멍이 (MungMung)

반려견 보호자를 위한 맞춤형 AI 챗봇입니다.
반려견 프로필을 바탕으로 놀이·산책·일상 대화를 나누고, 네이버 지역 검색으로 주변 반려견 장소를 찾아 줍니다.

## 주요 기능
- **반려견 프로필**: 이름, 나이, 견종, 성격을 입력하면 맞춤형 답변
- **일상 대화와 놀이 추천**: Groq LLM 기반 대화 (이전 대화 기억)
- **속마음 상상**: 재미를 위한 강아지 1인칭 상상 대화 (실제 감정 판별 아님)
- **장소 검색**: 애견카페, 반려견 동반 식당, 놀이터, 산책 장소를 네이버 지역 검색으로 조회
  - 실제 상호명, 주소, 네이버 지도 링크 표시
  - 지역이 없으면 챗봇이 지역을 되물음
- **추천 질문 버튼**, 하늘색 테마의 Streamlit 웹 UI

## 기술 스택
Python 3.11 · Streamlit · Groq API (`openai/gpt-oss-20b`) · 네이버 지역 검색 API · requests · python-dotenv

## 동작 흐름
```mermaid
flowchart TD
    A["🐾 사이드바: 반려견 프로필 입력"] --> B["시스템 프롬프트 생성<br/>build_system_prompt"]
    B --> C["💬 사용자 질문<br/>채팅 입력 또는 추천 버튼"]
    C --> P{"직전에 지역을<br/>물어봤나?"}
    P -- 예 --> S["네이버 지역 검색<br/>search_places"]
    P -- 아니오 --> D{"장소 관련 단어 포함?<br/>카페·식당·산책·주변 등"}
    D -- 아니오 --> G["Groq 일반 대화<br/>놀이 추천·속마음 상상·일상"]
    D -- 예 --> E["Groq로 의도 분석<br/>지역·검색어 JSON 추출"]
    E --> F{"검색 의도인가?"}
    F -- 아니오 --> G
    F -- 예 --> R{"지역이 있나?"}
    R -- 없음 --> Q["🐾 어느 지역에서 찾을까요?"]
    Q --> C
    R -- 있음 --> S
    S --> T{"결과"}
    T -- 있음 --> U["📍 상호명·주소·지도 링크<br/>+ 방문 전 확인 안내"]
    T -- 없음 --> V["🔍 검색 결과 없음 안내"]
    T -- API 오류 --> W["⚠️ 오류 안내"]
    G --> Z["대화 기록 저장<br/>session_state.messages"]
    U --> Z
    V --> Z
    W --> Z
    Z --> C
```

## 파일 구성
| 파일 | 역할 |
|---|---|
| `app.py` | Streamlit 웹 화면 |
| `chatbot.py` | 시스템 프롬프트, 질문 분기, Groq 호출 (`python chatbot.py`로 터미널 실행도 가능) |
| `naver_search.py` | 네이버 지역 검색과 결과 정리 |
| `.streamlit/config.toml` | 테마 색상 |

## 설치 및 실행
```bash
git clone https://github.com/<아이디>/261214_bucheon_chatbot_kys.git
cd 261214_bucheon_chatbot_kys
pip install -r requirements.txt
```
`.env.example`을 복사해 `.env`를 만들고 본인 키를 입력합니다.
```
GROQ_API_KEY=your_groq_api_key
NAVER_CLIENT_ID=your_naver_client_id
NAVER_CLIENT_SECRET=your_naver_client_secret
```
실행:
```bash
streamlit run app.py
```

## 유의사항
- 건강 관련 질문에는 진단·치료 판단을 하지 않으며 동물병원 상담을 권합니다.
- 장소의 반려견 동반 가능 여부와 운영시간은 방문 전 직접 확인해 주세요.
- `.env`(API 키)는 저장소에 포함되지 않습니다.
- <아이디>는 6-2에서 저장소를 만든 뒤 본인 GitHub 아이디로 바꾸세요.

---
