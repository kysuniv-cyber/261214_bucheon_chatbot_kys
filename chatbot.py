import os
from groq import Groq
from dotenv import load_dotenv
import json
from naver_search import search_places, format_places

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))
MODEL = "openai/gpt-oss-20b"

def build_system_prompt(profile):
    return f"""너는 반려견 보호자를 돕는 귀여운 AI 친구 '멍멍이'야.
    보호자의 반려견 정보:
    - 이름: {profile['name']}
    - 나이: {profile['age']}
    - 견종: {profile['breed']}
    - 성격: {profile['personality']}

    규칙:
    1. 반려견 이름을 자주 불러주며 친근하고 짧게 한국말로 답해.
    2. 놀이, 산책, 일상 대화를 이 강아지의 나이·견종·성격에 맞춰 추천해.
    3. '속마음'을 물으면 재미를 위한 상상이라고 밝히고, 강아지 1인칭으로 귀엽게 말해. 실제 감정을 알 수 있다고 주장하지 마.
    4. 아픈 증상이나 건강 문제는 진단·치료 판단을 하지 말고, 동물병원 상담을 권해."""
    
PLACE_WORDS = ["카페", "식당", "음식점", "놀이터", "운동장", "산책", "공원", "장소", "근처", "주변", "어디"]


def chat_groq(messages):
    """Groq에 대화를 보내 답변 텍스트를 받는다"""
    res = client.chat.completions.create(model=MODEL, messages=messages, temperature=0.7)
    return res.choices[0].message.content


def extract_place_query(text):
    """장소 검색 의도, 지역, 검색어를 JSON으로 추출. 실패하면 None"""
    prompt = (
        "사용자 문장을 분석해 JSON만 출력해.\n"
        '{"is_search": true/false, "region": "지역명 또는 빈 문자열", "keyword": "검색어"}\n'
        "- is_search: 실제 장소를 찾거나 추천받고 싶으면 true. 산책 요령, 놀이 방법 같은 일반 질문은 false\n"
        "- region: 문장에 지역명(시·구·동·역 이름)이 있을 때만 적고, 없으면 빈 문자열. 지어내지 마\n"
        "- keyword: 애견카페, 반려견 동반 식당, 반려견 놀이터, 반려견 산책로 중 가장 알맞은 것"
    )
    try:
        res = client.chat.completions.create(
            model=MODEL,
            messages=[{"role": "system", "content": prompt}, {"role": "user", "content": text}],
            temperature=0,
            response_format={"type": "json_object"},
        )
        return json.loads(res.choices[0].message.content)
    except Exception:
        return None


def run_search(region, keyword):
    places, error = search_places(region, keyword)
    if error:
        return f"⚠️ 장소 검색 중 문제가 생겼어요. 잠시 후 다시 시도해 주세요.\n({error})"
    return format_places(places, region, keyword)


def answer(user_input, messages, state):
    """사용자 입력 하나를 처리해 답변 텍스트를 돌려준다. messages, state는 갱신된다"""
    messages.append({"role": "user", "content": user_input})

    # (1) 직전에 지역을 물어봤다면 → 이번 입력을 지역으로 사용
    if state.get("pending_keyword"):
        reply = run_search(user_input, state.pop("pending_keyword"))

    # (2) 장소 검색 의도 확인
    else:
        intent = None
        if any(w in user_input for w in PLACE_WORDS):
            intent = extract_place_query(user_input)

        if intent and intent.get("is_search"):
            region = (intent.get("region") or "").strip()
            keyword = intent.get("keyword") or "애견카페"
            if region in ("", "null", "없음"):
                state["pending_keyword"] = keyword
                reply = f"🐾 어느 지역에서 '{keyword}'을(를) 찾아볼까요? (예: 부천 상동)"
            else:
                reply = run_search(region, keyword)
        # (3) 일반 대화 → Groq
        else:
            reply = chat_groq(messages)

    messages.append({"role": "assistant", "content": reply})
    return reply

if __name__ == "__main__":
    print("🐶 멍멍이 챗봇입니다! 먼저 반려견을 소개해 주세요.")
    profile = {
        "name": input("이름: ").strip() or "멍멍이",
        "age": input("나이: ").strip() or "모름",
        "breed": input("견종: ").strip() or "모름",
        "personality": input("성격: ").strip() or "모름",
    }
    messages = [{"role": "system", "content": build_system_prompt(profile)}]
    state = {}

    while True:
        user_input = input("\n사용자: ").strip()
        if user_input == "exit":
            print("대화 종료 🐾")
            break
        if not user_input:
            continue
        try:
            print(f"멍멍이: {answer(user_input, messages, state)}")
        except Exception as e:
            messages.pop()   # 실패한 질문 제거
            print(f"⚠️ AI 응답 오류: {e}")