import os
import streamlit as st
from dotenv import load_dotenv, find_dotenv
from google import genai

load_dotenv(find_dotenv())

st.set_page_config(
    page_title="AI Assistant",
    page_icon="💬",
    layout="wide",
    initial_sidebar_state="expanded",
)

# 1. Auth gate: block access until logged in
if not st.user.is_logged_in:
    st.title("🔐 Sign In Required")
    st.write("Please sign in to access the Enterprise Knowledge Assistant.")
    if st.button("Log in", type="primary"):
        st.login()
    st.stop()

# 2. Only runs after successful authentication
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

if "messages" not in st.session_state:
    st.session_state.messages = []

with st.sidebar:
    st.header("Controls")
    st.caption(f"Signed in as: {st.user.get('email', st.user.get('name', 'User'))}")
    if st.button("Log out", use_container_width=True):
        st.logout()
    if st.button("Clear Chat History", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

st.title("🤖 Enterprise Knowledge Assistant")
st.divider()
st.write(
    "Welcome to the Enterprise Knowledge Assistant! Ask any question related to our enterprise knowledge base, and the AI will provide you with an answer."
)
question = st.chat_input("Ask a question you want to know about our enterprise ...")

if question:
    with st.chat_message("user"):
        st.write(question)

    try:
        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=question,
        )
        with st.chat_message("assistant"):
            st.write(response.text)
    except Exception as e:
        st.error(f"Error: {e}")


#----------------------------------------------------------------------------------------------------------------------------------------------------------------------

import base64
from pathlib import Path

def set_sidebar_bg(image_path):
    with open(image_path, "rb") as img_file:
        encoded = base64.b64encode(img_file.read()).decode()
        
    st.markdown(
        f"""
        <style>
        /* Set the full sidebar background image */
        [data-testid="stSidebar"] {{
            background-image: linear-gradient(rgba(15, 23, 42, 0.65), rgba(15, 23, 42, 0.75)), 
                              url("data:image/png;base64,{encoded}");
            background-size: cover;
            background-position: center;
            background-repeat: no-repeat;
        }}
        
        /* Ensure sidebar text and icons remain bright and readable */
        [data-testid="stSidebar"] * {{
            color: #ffffff;
        }}

        /* Style sidebar buttons/expanders with a subtle frosted glass look */
        [data-testid="stSidebar"] .stButton > button,
        [data-testid="stSidebar"] [data-testid="stExpander"] {{
            background-color: rgba(255, 255, 255, 0.12);
            backdrop-filter: blur(8px);
            border: 1px solid rgba(255, 255, 255, 0.25);
            border-radius: 10px;
        }}
        </style>
        """,
        unsafe_allow_html=True
    )

# Call the function with your image path (verify .png vs .jpg)
img_path = Path(__file__).resolve().parents[2] / "Web_images" / "background-gradient-lights.jpg"
set_sidebar_bg(img_path)

with st.sidebar:
    st.title("Enterprise Knowledge Assistant")
    st.divider()
    
    with st.expander("About"):
        st.write(
            "Enterprise Knowledge Assistant is an intelligent search and knowledge "
            "management solution that delivers precise, context-aware answers."
        )
        
    with st.expander("Contact"):
        st.write("For support or inquiries, contact us at:")
        st.code("support@enterprise-knowledge-assistant.com", language=None)




#DESIGNING OF THE WEBSITE AND ANIMATION OF THE WEBSITE
with st.container(key="welcome_hero"):
    st.html(
        """
        <style>
        .st-key-welcome_hero .knowledge-hero {
            position: relative;
            display: flex;
            align-items: center;
            min-height: 220px;
            margin: 1.25rem 0 1.5rem;
            padding: clamp(1.5rem, 5vw, 3.25rem);
            overflow: hidden;
            border: 1px solid rgba(255, 255, 255, 0.2);
            border-radius: 22px;
            background: linear-gradient(115deg, rgba(18, 12, 35, 0.78), rgba(38, 17, 54, 0.48));
            box-shadow: 0 18px 48px rgba(16, 5, 28, 0.2);
            backdrop-filter: blur(14px);
            animation: hero-arrive 650ms ease-out both;
        }

        .st-key-welcome_hero .knowledge-hero-copy {
            position: relative;
            z-index: 1;
            max-width: 68%;
        }

        .st-key-welcome_hero .knowledge-hero-eyebrow {
            margin: 0 0 0.55rem;
            color: #f3b7ff;
            font-size: 0.72rem;
            font-weight: 700;
            letter-spacing: 0.16em;
        }

        .st-key-welcome_hero .knowledge-hero h2 {
            margin: 0;
            color: #fff;
            font-size: clamp(1.6rem, 3.5vw, 2.35rem);
            line-height: 1.15;
        }

        .st-key-welcome_hero .knowledge-hero-copy > p:last-child {
            max-width: 32rem;
            margin: 0.75rem 0 0;
            color: rgba(255, 255, 255, 0.82);
            font-size: 1rem;
        }

        .st-key-welcome_hero .knowledge-orbit {
            position: absolute;
            top: 50%;
            right: 9%;
            width: 150px;
            aspect-ratio: 1;
            transform: translateY(-50%);
            animation: hero-float 5s ease-in-out infinite;
        }

        .st-key-welcome_hero .knowledge-orbit::before,
        .st-key-welcome_hero .knowledge-orbit::after,
        .st-key-welcome_hero .knowledge-orbit-ring {
            position: absolute;
            inset: 12%;
            border: 1px solid rgba(255, 213, 255, 0.56);
            border-radius: 50%;
            content: "";
        }

        .st-key-welcome_hero .knowledge-orbit::before {
            inset: 27%;
            border-color: rgba(255, 255, 255, 0.36);
            box-shadow: 0 0 34px rgba(232, 90, 255, 0.56), inset 0 0 26px rgba(129, 117, 255, 0.34);
            animation: hero-pulse 3.2s ease-in-out infinite;
        }

        .st-key-welcome_hero .knowledge-orbit::after {
            inset: 0;
            border-color: rgba(255, 255, 255, 0.25);
            transform: rotate(-28deg) scaleY(0.42);
        }

        .st-key-welcome_hero .knowledge-orbit-ring {
            inset: 5%;
            border-color: rgba(255, 190, 255, 0.42);
            transform: rotate(38deg) scaleY(0.58);
        }

        .st-key-welcome_hero .knowledge-orbit-ring::after {
            position: absolute;
            top: 15%;
            left: 16%;
            width: 9px;
            height: 9px;
            border-radius: 50%;
            background: #ffe2ff;
            box-shadow: 0 0 16px 4px rgba(255, 164, 255, 0.9);
            content: "";
        }

        @keyframes hero-arrive {
            from { opacity: 0; transform: translateY(10px); }
            to { opacity: 1; transform: translateY(0); }
        }

        @keyframes hero-float {
            0%, 100% { transform: translateY(-50%); }
            50% { transform: translateY(calc(-50% - 8px)); }
        }

        @keyframes hero-pulse {
            0%, 100% { opacity: 0.72; transform: scale(0.94); }
            50% { opacity: 1; transform: scale(1.06); }
        }

        @media (max-width: 640px) {
            .st-key-welcome_hero .knowledge-hero-copy {
                max-width: 100%;
            }

            .st-key-welcome_hero .knowledge-orbit {
                right: -28px;
                opacity: 0.38;
            }
        }

        @media (prefers-reduced-motion: reduce) {
            .st-key-welcome_hero .knowledge-hero,
            .st-key-welcome_hero .knowledge-orbit,
            .st-key-welcome_hero .knowledge-orbit::before {
                animation: none;
            }
        }
        </style>
        <section class="knowledge-hero" aria-labelledby="knowledge-hero-title">
            <div class="knowledge-hero-copy">
                <p class="knowledge-hero-eyebrow">KNOWLEDGE, WITHOUT THE HUNT</p>
                <h2 id="knowledge-hero-title">Your next answer starts here.</h2>
                <p>Ask about policies, project updates, or everyday processes to get started.</p>
            </div>
            <div class="knowledge-orbit" aria-hidden="true">
                <span class="knowledge-orbit-ring"></span>
            </div>
        </section>
        """
    )
#IMAGE AND GLOW EFFECT 
bg_image_path = Path(__file__).resolve().parents[2] / "Web_images" / "Screenshot 2026-12-10 002911.png"
bg_image = base64.b64encode(bg_image_path.read_bytes()).decode("utf-8")

st.markdown(
    f"""
    <style>
    [data-testid="stAppViewContainer"] {{
        background-image: url("data:image/png;base64,{bg_image}");
        background-size: cover;
        background-position: width 100% height 100%;
        background-repeat: no-repeat;
        background-attachment: fixed;
    }}

    [data-testid="stHeader"],
    [data-testid="stBottom"],
    [data-testid="stBottom"] > div {{
        background: transparent !important;
    }}
    </style>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    """
    <style>
    [data-testid="stChatInput"] {
        box-shadow: 10px 10px 10px rgba(500, 150, 241, 2.9);
        border-radius: 7px;
    }
    </style>
    """,
    unsafe_allow_html=True,
)




















