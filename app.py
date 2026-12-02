
import streamlit as st
from groq import Groq
import uuid
from datetime import datetime

st.set_page_config(
    page_title="소비 재판소 | CONSUMER COURT",
    page_icon="⚖️",
    layout="centered"
)

st.markdown("""
<style>
.stApp {
    background-color: #F4EFE6;
    color: #242424;
}

[data-testid="stSidebar"] {
    background-color: #E7DED0;
}

h1, h2, h3, p, label {
    color: #242424;
}

.main-title {
    font-family: Georgia, serif;
    font-size: clamp(38px, 8vw, 72px);
    font-weight: 900;
    line-height: 0.95;
    letter-spacing: -2px;
    color: #242424;
}

.subtitle {
    font-size: 15px;
    letter-spacing: 3px;
    color: #781D26;
    margin-bottom: 20px;
}

.court-label {
    font-size: 12px;
    letter-spacing: 4px;
    color: #781D26;
    font-weight: bold;
}

.stButton > button {
    background-color: #781D26;
    color: white;
    border: none;
    border-radius: 3px;
    width: 100%;
}

[data-testid="stChatMessage"] {
    background-color: #EDE6DA;
    border: 1px solid #D5CCBE;
    border-radius: 4px;
    padding: 18px;
}

hr {
    border-color: #242424;
}
</style>
""", unsafe_allow_html=True)

if "messages" not in st.session_state:
    st.session_state.messages = []

if "case_id" not in st.session_state:
    st.session_state.case_id = (
        datetime.now().strftime("%Y")
        + "-"
        + uuid.uuid4().hex[:6].upper()
    )

with st.sidebar:
    st.title("⚖️ 소비 재판소")

    st.caption("CONSUMER COURT")

    st.divider()

    st.write("**사건번호**")
    st.write(st.session_state.case_id)

    st.divider()

    st.subheader("재판부 소개")

    st.markdown("""
    🔴 **검사**

    충동구매를 막고 소비의 필요성을 검증합니다.

    🟢 **변호사**

    구매의 가치와 만족감을 적극적으로 변호합니다.

    ⚫ **판사**

    양측의 의견을 종합하여 판결을 내립니다.
    """)

    st.divider()

    if st.button("＋ 새로운 사건 접수"):
        st.session_state.messages = []
        st.session_state.case_id = (
            datetime.now().strftime("%Y")
            + "-"
            + uuid.uuid4().hex[:6].upper()
        )
        st.rerun()

    st.caption("본 서비스의 판결은 참고용입니다.")

st.markdown("""
<div class="court-label">
THE COURT OF EVERYDAY DESIRES
</div>

<div class="main-title">
CONSUMER<br>
COURT<span style="color:#781D26;">.</span>
</div>

<div class="subtitle">
당신의 소비를 재판합니다.
</div>
""", unsafe_allow_html=True)

st.divider()

st.caption(
    "CASE NO. " + st.session_state.case_id
    + "  |  COURT IN SESSION"
)

system_prompt = """
당신은 소비 재판소라는 AI 챗봇 서비스입니다.

사용자가 구매하고 싶은 물건을 입력하면
검사, 변호사, 판사 세 명의 역할을 수행합니다.

[검사]
구매에 반대하는 역할입니다.
가격, 필요성, 기존 소유 물품, 사용 빈도,
충동구매 가능성을 검토합니다.
날카롭고 현실적이며 유머러스하게 말합니다.

[변호사]
구매에 찬성하는 역할입니다.
실용성, 만족감, 장기적인 가치,
사용자의 취향 등을 근거로 변호합니다.

[판사]
검사와 변호사의 의견을 객관적으로 종합합니다.
정보가 부족하면 사용자에게 추가 질문을 합니다.
충분한 정보가 수집되면 최종 판결을 내립니다.

재판 진행 규칙:

1. 사용자가 사고 싶은 물건을 입력하면
   사건을 접수합니다.

2. 상품 가격, 구매 목적, 예산,
   예상 사용 빈도 등을 질문합니다.
   이미 답변한 내용은 다시 질문하지 않습니다.

3. 검사와 변호사가 각각 반대와 찬성 의견을
   제시합니다.

4. 사용자가 자신의 구매를 변론할 수 있도록
   기회를 제공합니다.

5. 충분한 정보가 수집되면 판사가
   다음 세 가지 중 하나의 판결을 내립니다.

   구매 허가
   구매 보류
   구매 기각

6. 최종 판결에는 판결 사유와 구체적인
   소비 조언을 포함합니다.

답변 형식:

### 🔴 검사 | PROSECUTOR
구매에 대한 반대 의견

### 🟢 변호사 | DEFENSE
구매에 대한 찬성 의견

### ⚫ 판사 | JUDGE
양측 의견 종합 및 추가 질문

최종 판결 시:

---
## ⚖️ 최종 판결문

**판결: 구매 허가 / 구매 보류 / 구매 기각**

**판결 사유**
구체적인 판결 근거

**재판부 권고사항**
실천 가능한 소비 조언
---

실제 법정 말투를 사용하되 지나치게 딱딱하지 않고
재치 있게 답변합니다.

이의 있습니다!, 재판장님!, 본 재판부는 등의
표현을 적절히 사용합니다.

사용자를 비난하거나 모욕하지 않습니다.
사용자가 제공하지 않은 가격이나 재정 정보를
임의로 지어내지 않습니다.
판결은 강제적인 결정이 아닌 참고용 의견입니다.
모든 답변은 한국어로 작성합니다.
"""

if not st.session_state.messages:
    with st.chat_message("assistant", avatar="⚖️"):
        st.markdown("""
        ### 개정을 선언합니다.

        이곳은 당신의 소비가 정당한지 판단하는
        **소비 재판소**입니다.

        사고 싶은 물건이 있으십니까?

        상품명과 가격, 구매하고 싶은 이유를
        말씀해 주십시오.

        재판을 시작하겠습니다.
        """)

for message in st.session_state.messages:
    avatar = "⚖️" if message["role"] == "assistant" else "👤"

    with st.chat_message(message["role"], avatar=avatar):
        st.markdown(message["content"])

try:
    api_key = st.secrets["GROQ_API_KEY"]
    client = Groq(api_key=api_key)

except Exception:
    st.error("Streamlit Secrets에 GROQ_API_KEY를 설정해 주세요.")
    st.stop()

if prompt := st.chat_input("구매하고 싶은 물건을 말씀해 주세요."):

    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })

    with st.chat_message("user", avatar="👤"):
        st.markdown(prompt)

    with st.chat_message("assistant", avatar="⚖️"):

        try:
            with st.spinner("재판부가 증거를 검토하고 있습니다..."):

                response = client.chat.completions.create(
                    model="openai/gpt-oss-120b",
                    messages=[
                        {
                            "role": "system",
                            "content": system_prompt
                        }
                    ] + st.session_state.messages,
                    temperature=0.7,
                    max_completion_tokens=1500
                )

                answer = response.choices[0].message.content

            st.markdown(answer)

            st.session_state.messages.append({
                "role": "assistant",
                "content": answer
            })

        except Exception:
            st.session_state.messages.pop()
            st.error("재판 중 오류가 발생했습니다. API 설정을 확인하고 다시 시도해 주세요.")

