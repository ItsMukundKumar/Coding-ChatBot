import streamlit as st
import os
from google import genai
from dotenv import load_dotenv


# ---------------------------------------------------------
# Environment Configuration
# ---------------------------------------------------------
# Load environment variables for local development
load_dotenv()

# Retrieve API key (supports both local .env and Streamlit Cloud secrets)
api_key = os.getenv("GEMINI_API_KEY") or st.secrets.get("GEMINI_API_KEY")

# Halt execution if API key is not configured
if not api_key:
    st.error("GEMINI_API_KEY is not configured. Please set it in .env or Streamlit secrets.")
    st.stop()


# ---------------------------------------------------------
# Client Initialization
# ---------------------------------------------------------
# Initialize Gemini client with the provided API key
client = genai.Client(api_key=api_key)


# ---------------------------------------------------------
# Application UI Setup
# ---------------------------------------------------------
st.set_page_config(page_title="Coding Chatbot", page_icon="💬")
st.title("💬 Coding Chatbot")

# Subtitle / Author Credit
st.markdown(
    "<p style='text-align: right; font-size: 14px; color: gray;'>Created by Mukund Kumar</p>",
    unsafe_allow_html=True
)
st.markdown('---')

# ---------------------------------------------------------
# Session State Management
# ---------------------------------------------------------
# Maintain conversation history across user interactions
if "messages" not in st.session_state:
    st.session_state.messages = []


# ---------------------------------------------------------
# Render Chat History
# ---------------------------------------------------------
# Display all previous messages in the chat interface
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])


# ---------------------------------------------------------
# User Input Handling
# ---------------------------------------------------------
# Capture user input from chat interface
user_input = st.chat_input("Enter your query...")

if user_input:
    # Append user message to session state
    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })

    # Render user message in chat UI
    with st.chat_message("user"):
        st.markdown(user_input)

    # -----------------------------------------------------
    # Conversation Formatting
    # -----------------------------------------------------
    # Convert message history into a structured text prompt
    conversation = "\n".join(
        [f"{msg['role']}: {msg['content']}" for msg in st.session_state.messages]
    )

    # -----------------------------------------------------
    # Model Invocation
    # -----------------------------------------------------
    try:
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=conversation,
            config={
                "system_instruction": """
                You are a coding instructor.
                - Provide clear and structured explanations
                - Include examples where relevant
                - Maintain moderate response length
                - Focus on practical understanding
                """
            }
        )

        # Extract model response
        reply = response.text

    except Exception as error:
        # Handle runtime/API errors gracefully
        reply = f"Error occurred while generating response: {error}"

    # -----------------------------------------------------
    # Store and Render Assistant Response
    # -----------------------------------------------------
    st.session_state.messages.append({
        "role": "assistant",
        "content": reply
    })

    with st.chat_message("assistant"):
        st.markdown(reply)

