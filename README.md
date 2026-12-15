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