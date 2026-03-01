import streamlit as st
from mcp_client.llm_agent import MCPAgent

agent = MCPAgent("http://localhost:8000")

st.title("🚀 AI Cloud Controller")

# AWS credentials
access_key = st.text_input("Access Key", type="password")
secret_key = st.text_input("Secret Key", type="password")
region = st.text_input("Region")

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

user_input = st.chat_input("Ask something about your EC2 instances...")

if user_input:

    aws_config = {
        "access_key": access_key,
        "secret_key": secret_key,
        "region": region
    }

    result = agent.run(user_input, aws_config)

    st.session_state.chat_history.append(("You", user_input))
    st.session_state.chat_history.append(("AI", result))

for role, message in st.session_state.chat_history:
    with st.chat_message(role):
        st.write(message)