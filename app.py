import streamlit as st
from chatbot import build_system_prompt, answer

st.set_page_config(page_title="멍멍이", page_icon="🐶")
st.markdown("""
<style>
.stApp { background: linear-gradient(180deg, #E8F4FD 0%, #FFFFFF 35%); }
h1 { color: #2B7BB9; }
div.stButton > button {
    border-radius: 20px;
    border: 1.5px solid #A8D8F5;
    background: #FFFFFF;
}
div.stButton > button:hover { background: #E8F4FD; border-color: #4FA8E0; }
</style>
""", unsafe_allow_html=True)

st.title("🐶 멍멍이 🐾")
st.caption("반려견 보호자를 위한 AI 친구 · 장소 정보는 네이버 지역 검색 결과예요")

# ---------- 1. 상태 초기화 (처음 한 번만) ----------
if "profile" not in st.session_state:
    st.session_state.profile = {"name": "멍멍이", "age": "모름", "breed": "모름", "personality": "모름"}
if "messages" not in st.session_state:
    st.session_state.messages = [{"role": "system", "content": build_system_prompt(st.session_state.profile)}]
if "state" not in st.session_state:
    st.session_state.state = {}

# ---------- 2. 사이드바: 반려견 프로필 ----------
with st.sidebar:
    st.header("🐾 반려견 프로필")
    p = st.session_state.profile
    with st.form("profile_form"):
        name = st.text_input("이름", value=p["name"])
        age = st.text_input("나이", value=p["age"])
        breed = st.text_input("견종", value=p["breed"])
        personality = st.text_input("성격", value=p["personality"])
        saved = st.form_submit_button("프로필 저장")
    if saved:
        st.session_state.profile = {
            "name": name.strip() or "멍멍이",
            "age": age.strip() or "모름",
            "breed": breed.strip() or "모름",
            "personality": personality.strip() or "모름",
        }
        # 대화는 유지하고 시스템 프롬프트만 교체
        st.session_state.messages[0]["content"] = build_system_prompt(st.session_state.profile)
        st.success("프로필을 저장했어요!")

    if st.button("대화 초기화"):
        st.session_state.messages = [{"role": "system", "content": build_system_prompt(st.session_state.profile)}]
        st.session_state.state = {}
        st.rerun()
        
# ---------- 추천 질문 버튼 ----------
SUGGESTIONS = ["오늘 뭐 하고 놀까?", "주변 애견카페 추천해 줘", "우리 강아지 속마음은?", "산책 장소 추천해 줘"]
st.markdown("**🐾 이런 걸 물어볼 수 있어요**")
clicked = None
cols = st.columns(2)
for i, q in enumerate(SUGGESTIONS):
    if cols[i % 2].button(q, width="stretch"):
        clicked = q

# ---------- 3. 지난 대화 표시 ----------
for m in st.session_state.messages[1:]:          # 0번(system)은 숨김
    with st.chat_message(m["role"], avatar="🐶" if m["role"] == "assistant" else None):
        st.markdown(m["content"])

# ---------- 4. 새 입력 처리 ----------
user_input = st.chat_input("멍멍이에게 물어보세요") or clicked
if user_input and user_input.strip():
    with st.chat_message("user"):
        st.markdown(user_input)
    with st.chat_message("assistant", avatar="🐶"):
        with st.spinner("멍멍이가 생각 중이에요... 🐾"):
            try:
                reply = answer(user_input.strip(), st.session_state.messages, st.session_state.state)
                st.markdown(reply)
            except Exception as e:
                st.session_state.messages.pop()   # 실패한 질문 제거
                st.error(f"응답을 가져오지 못했어요. 잠시 후 다시 시도해 주세요.\n\n({e})")