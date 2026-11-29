import sys
import base64
from pathlib import Path
import streamlit as st


# =========================================================
# 1. Project Path
# =========================================================

PROJECT_ROOT = Path(__file__).resolve().parent.parent
ASSETS_DIR = Path(__file__).resolve().parent / "assets"

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))


# =========================================================
# 2. Import RAG Chain
# =========================================================

from LLM.chain import chain


# =========================================================
# 3. Page Configuration
# =========================================================

st.set_page_config(
    page_title="Herbes | مساعد طب الأعشاب",
    page_icon="🌿",
    layout="centered",
)


# =========================================================
# 4. Hero Image
#    - حطي صورة باسم hero.jpg داخل فولدر assets بجانب الملف ده
#    - لو مفيش صورة، هيظهر تصميم نباتي جاهز بدل الصورة
#    - أو حطي رابط صورة في HERO_URL
# =========================================================

HERO_URL = ""  # مثال: "https://images.unsplash.com/photo-...?w=1600"

# رسمة أوراق نباتات (SVG) كخلفية احتياطية، بدون أي ملفات خارجية
LEAF_PATTERN = (
    "url(\"data:image/svg+xml;utf8,"
    "<svg xmlns='http://www.w3.org/2000/svg' width='180' height='180' viewBox='0 0 180 180'>"
    "<g fill='none' stroke='%23d9c27a' stroke-opacity='0.22' stroke-width='1.6' stroke-linecap='round'>"
    "<path d='M30 140C30 90 60 55 100 45C105 90 80 130 30 140Z'/>"
    "<path d='M30 140C55 110 75 85 100 45'/>"
    "<path d='M130 60C130 35 145 20 165 15C167 38 155 55 130 60Z'/>"
    "<path d='M130 60C142 46 152 34 165 15'/>"
    "<path d='M120 165C120 145 132 132 150 128C152 146 142 160 120 165Z'/>"
    "</g></svg>\")"
)


def get_hero_layers() -> str:
    """يرجع طبقات الخلفية الخاصة بالـ hero."""
    overlay = (
        "linear-gradient(160deg, rgba(14,50,37,0.88) 0%, "
        "rgba(30,82,58,0.78) 55%, rgba(58,110,70,0.70) 100%)"
    )

    for name, mime in (
        ("hero.jpg", "image/jpeg"),
        ("hero.jpeg", "image/jpeg"),
        ("hero.png", "image/png"),
        ("hero.webp", "image/webp"),
    ):
        path = ASSETS_DIR / name
        if path.exists():
            b64 = base64.b64encode(path.read_bytes()).decode()
            return f"{overlay}, url(data:{mime};base64,{b64}) center/cover no-repeat"

    if HERO_URL:
        return f"{overlay}, url('{HERO_URL}') center/cover no-repeat"

    return (
        f"{LEAF_PATTERN} 0 0/180px 180px, "
        "linear-gradient(160deg, #0e3225 0%, #1e523a 55%, #3a6e46 100%)"
    )


# =========================================================
# 5. Custom CSS
# =========================================================

CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Aref+Ruqaa:wght@700&family=IBM+Plex+Sans+Arabic:wght@400;500;600;700&display=swap');

:root {
    --forest: #0e3225;
    --leaf: #2f6b47;
    --sage: #8fb996;
    --mint: #eef5ea;
    --honey: #d9a441;
    --honey-dark: #b9822a;
    --ink: #1f3a2d;
    --muted: #5f7867;
}

/* ---------- Base ---------- */

.stApp {
    background:
        radial-gradient(circle at 12% 8%, rgba(143,185,150,0.28) 0, transparent 38%),
        radial-gradient(circle at 92% 30%, rgba(217,164,65,0.14) 0, transparent 34%),
        var(--mint);
}

.stApp, .stApp p, .stApp label, .stApp input, .stApp button, .stApp li {
    font-family: 'IBM Plex Sans Arabic', sans-serif;
}

#MainMenu, footer, header[data-testid="stHeader"] { visibility: hidden; height: 0; }

.block-container {
    max-width: 860px;
    padding-top: 1.5rem;
    padding-bottom: 3rem;
}

/* ---------- Hero ---------- */

.hero {
    position: relative;
    overflow: hidden;
    border-radius: 28px;
    padding: 56px 32px 62px;
    margin-bottom: 34px;
    text-align: center;
    background: __HERO__;
    box-shadow: 0 24px 50px -22px rgba(14,50,37,0.65);
}

.hero::after {
    content: "";
    position: absolute;
    inset: auto 0 0 0;
    height: 6px;
    background: linear-gradient(90deg, var(--honey), #f0d589, var(--honey));
}

.hero-brand {
    font-size: 58px;
    font-weight: 700;
    color: #ffffff;
    letter-spacing: 1.5px;
    line-height: 1.1;
    direction: ltr;
}

.hero-tagline {
    font-family: 'Aref Ruqaa', serif;
    font-size: 34px;
    color: #f0d589;
    margin: 14px 0 10px;
    line-height: 1.5;
}

.hero-desc {
    max-width: 520px;
    margin: 0 auto;
    color: rgba(255,255,255,0.86);
    font-size: 17px;
    line-height: 1.9;
    direction: rtl;
}

/* ---------- Section titles ---------- */

.section-title {
    direction: rtl;
    text-align: right;
    font-size: 21px;
    font-weight: 700;
    color: var(--forest);
    margin: 8px 0 14px;
    padding-right: 12px;
    border-right: 4px solid var(--honey);
}

/* ---------- Suggestion cards ---------- */

[class*="st-key-sug"] button {
    background: #ffffff !important;
    color: var(--forest) !important;
    border: 1.5px solid #cfe2c8 !important;
    border-radius: 18px !important;
    padding: 20px 10px !important;
    min-height: 92px;
    font-weight: 600 !important;
    box-shadow: 0 8px 22px -14px rgba(14,50,37,0.45);
    transition: border-color .2s ease, transform .2s ease, box-shadow .2s ease;
}

[class*="st-key-sug"] button p {
    color: var(--forest) !important;
    font-size: 17px !important;
    line-height: 1.7;
}

[class*="st-key-sug"] button:hover {
    border-color: var(--honey) !important;
    transform: translateY(-3px);
    box-shadow: 0 14px 26px -14px rgba(185,130,42,0.55);
}

/* ---------- Input ---------- */

.stTextInput label p {
    color: var(--forest) !important;
    font-size: 18px !important;
    font-weight: 700 !important;
}

.stTextInput input {
    background: #ffffff !important;
    border: 2px solid #cfe2c8 !important;
    border-radius: 16px !important;
    padding: 16px 18px !important;
    color: var(--ink) !important;
    font-size: 18px !important;
    direction: rtl;
    text-align: right;
}

.stTextInput input:focus {
    border-color: var(--leaf) !important;
    box-shadow: 0 0 0 4px rgba(47,107,71,0.14) !important;
}

.stTextInput > label { direction: rtl; width: 100%; text-align: right; }

/* ---------- Main button ---------- */

.st-key-ask button {
    background: linear-gradient(135deg, var(--leaf), var(--forest)) !important;
    border: none !important;
    border-radius: 16px !important;
    padding: 14px 20px !important;
    box-shadow: 0 12px 24px -12px rgba(14,50,37,0.8);
    transition: transform .2s ease, box-shadow .2s ease;
}

.st-key-ask button p {
    color: #ffffff !important;
    font-size: 18px !important;
    font-weight: 700 !important;
}

.st-key-ask button:hover {
    transform: translateY(-2px);
    box-shadow: 0 16px 28px -12px rgba(14,50,37,0.9);
}

/* ---------- Answer card ---------- */

.st-key-answer-card {
    background: #ffffff;
    border-radius: 22px;
    padding: 26px 30px;
    margin-top: 10px;
    border-top: 5px solid var(--honey);
    box-shadow: 0 18px 40px -22px rgba(14,50,37,0.55);
    direction: rtl;
    text-align: right;
}

.st-key-answer-card p,
.st-key-answer-card li {
    color: #2b4a38 !important;
    font-size: 18px !important;
    line-height: 2.05;
}

.st-key-answer-card strong { color: var(--forest); }

.answer-question {
    direction: rtl;
    text-align: right;
    color: var(--muted);
    font-size: 15px;
    margin-bottom: 4px;
}

.answer-heading {
    direction: rtl;
    text-align: right;
    font-family: 'Aref Ruqaa', serif;
    font-size: 30px;
    color: var(--leaf);
    margin: 0 0 8px;
}

/* ---------- Misc ---------- */

.stSpinner > div { border-top-color: var(--leaf) !important; }

.stAlert { direction: rtl; text-align: right; border-radius: 14px; }

.note {
    direction: rtl;
    text-align: center;
    color: var(--muted);
    font-size: 14px;
    line-height: 1.9;
    margin-top: 34px;
    padding-top: 18px;
    border-top: 1px solid #d4e4cb;
}

@media (max-width: 640px) {
    .hero { padding: 40px 18px 46px; }
    .hero-brand { font-size: 44px; }
    .hero-tagline { font-size: 27px; }
}

@media (prefers-reduced-motion: reduce) {
    * { transition: none !important; }
}
</style>
"""

st.markdown(CSS.replace("__HERO__", get_hero_layers()), unsafe_allow_html=True)


# =========================================================
# 6. Hero Header
# =========================================================

st.markdown(
    """
<div class="hero">
    <div class="hero-brand">🌿 Herbes</div>
    <div class="hero-tagline">اسألي الكتاب، يجاوبك النبات</div>
    <div class="hero-desc">
        مساعدك الذكي للبحث في كتاب طب الأعشاب.
        اكتبي اسم العشبة أو سؤالك، وهتلاقي الإجابة من الكتاب مباشرة.
    </div>
</div>
""",
    unsafe_allow_html=True,
)


# =========================================================
# 7. State & Callbacks
# =========================================================

st.session_state.setdefault("question_input", "")
st.session_state.setdefault("auto_run", False)
st.session_state.setdefault("last_result", None)


def pick_question(q: str) -> None:
    """لما تضغطي على سؤال مقترح: يتكتب في الخانة ويتنفذ على طول."""
    st.session_state["question_input"] = q
    st.session_state["auto_run"] = True


def submit_from_enter() -> None:
    """لما تضغطي Enter في خانة السؤال."""
    st.session_state["auto_run"] = True


# =========================================================
# 8. Suggested Questions
# =========================================================

st.markdown('<div class="section-title">🌱 جربي تسألي</div>', unsafe_allow_html=True)

suggested_questions = [
    ("🍯", "ما فوائد العسل؟"),
    ("🧄", "ما فوائد الثوم؟"),
    ("🌼", "ما استخدامات البابونج؟"),
]

cols = st.columns(len(suggested_questions))
for i, (col, (icon, question)) in enumerate(zip(cols, suggested_questions)):
    with col:
        st.button(
            f"{icon}\n\n{question}",
            key=f"sug_{i}",
            use_container_width=True,
            on_click=pick_question,
            args=(question,),
        )

st.write("")


# =========================================================
# 9. User Input
# =========================================================

st.markdown('<div class="section-title">✍️ اكتبي سؤالك</div>', unsafe_allow_html=True)

query = st.text_input(
    "سؤالك عن الأعشاب",
    key="question_input",
    placeholder="مثلاً: ما فوائد العسل؟",
    label_visibility="collapsed",
    on_change=submit_from_enter,
)

ask_clicked = st.button("اسألي Herbes 🌿", key="ask", use_container_width=True)


# =========================================================
# 10. Run RAG Chain
# =========================================================

should_run = ask_clicked or st.session_state.pop("auto_run", False)

if should_run:
    if query.strip():
        with st.spinner("جاري البحث في الكتاب..."):
            try:
                result = chain.invoke(query)

                answer = result["answer"]
                llm_used = result["llm_used"]
                context = result["context"]

                st.session_state["last_result"] = {
                    "question": query.strip(),
                    "answer": answer,
                    "llm_used": llm_used,
                    "context": context,
                }

            except Exception as e:
                st.session_state["last_result"] = None
                st.error(f"حدث خطأ أثناء البحث: {e}")

    else:
        st.session_state["last_result"] = None
        st.warning("اكتبي سؤالك الأول.")
# =========================================================

# =========================================================
# 11. Answer
# =========================================================

if st.session_state["last_result"]:

    result = st.session_state["last_result"]

    last_q = result["question"]
    last_a = result["answer"]
    llm_used = result["llm_used"]
    context = result["context"]

    st.write("")

    with st.container(key="answer-card"):

        st.markdown(
            f"""
            <div class="answer-question">{last_q}</div>
            <div class="answer-heading">🌿 الإجابة</div>
            """,
            unsafe_allow_html=True,
        )

        # عرض الإجابة فقط
        st.markdown(last_a)

        # اسم الموديل المستخدم
        st.caption(f"🤖 الموديل المستخدم: {llm_used}")

        # النص المسترجع من الكتاب
        with st.expander("📖 النص المسترجع من الكتاب"):
            st.markdown(context)

# =========================================================
# 12. Footer Note
# =========================================================

st.markdown(
    """
<div class="note">
    الإجابات مأخوذة من كتاب طب الأعشاب للتعريف والمعلومة فقط،
    وليست بديلاً عن استشارة الطبيب.
</div>
""",
    unsafe_allow_html=True,
)