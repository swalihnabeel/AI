
import streamlit as st
import os

from dotenv import load_dotenv
from groq import Groq


# ==========================================
# 1. LOAD API KEY
# ==========================================

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    st.error("Groq API key not found. Please check your .env file.")
    st.stop()

client = Groq(api_key=api_key)


# ==========================================
# 2. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="AI Smart Chatbot",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ==========================================
# 3. CUSTOM CSS
# ==========================================

st.markdown("""
<style>

/* Main application */

.stApp {
    background: linear-gradient(
        135deg,
        #0f172a,
        #111827,
        #1e1b4b
    );
    color: white;
}

/* Main heading */

.main-title {
    font-size: 42px;
    font-weight: 800;
    text-align: center;
    background: linear-gradient(
        90deg,
        #60a5fa,
        #c084fc,
        #f472b6
    );
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    margin-bottom: 5px;
}

/* Subtitle */

.subtitle {
    text-align: center;
    color: #9ca3af;
    font-size: 16px;
    margin-bottom: 30px;
}

/* Sidebar */

section[data-testid="stSidebar"] {
    background: #111827;
    border-right: 1px solid #374151;
}

/* Chat messages */

div[data-testid="stChatMessage"] {
    background-color: rgba(255,255,255,0.05);
    border: 1px solid rgba(255,255,255,0.08);
    border-radius: 15px;
    padding: 12px;
    margin-bottom: 12px;
}

/* Input box */

.stChatInputContainer {
    border-radius: 15px;
}

/* Buttons */

.stButton button {
    border-radius: 10px;
    border: none;
    background: linear-gradient(
        90deg,
        #6366f1,
        #9333ea
    );
    color: white;
    font-weight: bold;
}

/* Welcome card */

.welcome-card {
    background: rgba(255,255,255,0.05);
    border: 1px solid rgba(255,255,255,0.1);
    border-radius: 20px;
    padding: 25px;
    text-align: center;
    margin-top: 30px;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# 4. SESSION STATE
# ==========================================

if "messages" not in st.session_state:
    st.session_state.messages = []


# ==========================================
# 5. SIDEBAR
# ==========================================

with st.sidebar:

    st.markdown("# AI Assistant")

    st.caption("Your intelligent AI companion")

    st.divider()

    if st.button("➕ New Chat", use_container_width=True):

        st.session_state.messages = []

        st.rerun()

    st.divider()

    st.markdown("### 💡 Capabilities")

    st.write("• Answer questions")
    st.write("• Explain programming")
    st.write("• Generate Python code")
    st.write("• Help with learning")
    st.write("• Creative writing")

    st.divider()

    st.markdown("### ⚙️ Model Information")

    st.caption("Provider: Groq Cloud")
    st.caption("Model: GPT-OSS 120B")

    st.divider()

    st.caption("Developed using Python + Streamlit")


# ==========================================
# 6. MAIN HEADER
# ==========================================

st.markdown(
    '<div class="main-title">AI Smart Chatbot</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'Ask anything. Learn anything. Create anything.'
    '</div>',
    unsafe_allow_html=True
)


# ==========================================
# 7. WELCOME SCREEN
# ==========================================

if len(st.session_state.messages) == 0:

    with st.container(border=True):

        st.markdown("##  Welcome to AI Smart Chatbot!")

        st.write(
            """
            I am your personal AI assistant.

            Ask me questions, learn programming,
            explore AI concepts or generate ideas.
            """
        )

        st.markdown("### What would you like to explore today?")

        col1, col2, col3 = st.columns(3)

        with col1:
            if st.button("💻 Learn Python", use_container_width=True):
                st.session_state.pending_prompt = (
                    "Teach me Python programming from basics with examples."
                )
                st.rerun()

        with col2:
            if st.button("🤖 Explore AI", use_container_width=True):
                st.session_state.pending_prompt = (
                    "Explain Artificial Intelligence with real-life examples."
                )
                st.rerun()

        with col3:
            if st.button("📚 Learn Machine Learning", use_container_width=True):
                st.session_state.pending_prompt = (
                    "Explain Machine Learning and its different types."
                )
                st.rerun()
# ==========================================
# 8. DISPLAY CHAT HISTORY
# ==========================================

for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])


# ==========================================
# 9. CHAT INPUT
# ==========================================

prompt = st.chat_input("Message AI Smart Chatbot...")

# Check whether a suggestion was clicked

if "pending_prompt" in st.session_state:

    prompt = st.session_state.pop("pending_prompt")


if prompt:

    # Display user message

    with st.chat_message("user"):

        st.markdown(prompt)

    # Save user message

    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })


    # Generate AI response

    with st.chat_message("assistant"):

        with st.spinner("🤖 AI is thinking..."):

            try:

                response = client.chat.completions.create(

                    model="openai/gpt-oss-120b",

                    messages=[
                        {
                            "role": "system",
                            "content": (
                                "You are a helpful, friendly and "
                                "knowledgeable AI assistant. "
                                "Provide clear and understandable "
                                "answers. Use examples when helpful."
                            )
                        },
                        *st.session_state.messages
                    ],

                    temperature=0.7,

                    max_completion_tokens=2048

                )

                answer = response.choices[0].message.content

                st.markdown(answer)

                # Save AI response

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer
                })


            except Exception as e:

                st.error(f"Something went wrong: {e}")

                # Remove the failed user message

                st.session_state.messages.pop()
