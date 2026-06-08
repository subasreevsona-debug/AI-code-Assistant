import streamlit as st
from langchain_community.llms import Ollama

st.sidebar.title("Project Info")

st.sidebar.info(
    """
    AI Code Assistant

    Features:
    - Code Generator
    - Code Explainer
    - Bug Fixer
    - Code Optimizer

    Model:
    Llama 3.2 (Ollama)
    """
)

st.title("🤖 Industry-Oriented Generative AI Code Assistant")
st.caption("Built using Streamlit, Ollama, Llama 3.2, and Prompt Engineering")
if st.button("🗑 Clear History"):
    st.session_state.history = []

llm = Ollama(model="llama3.2")

# Chat history
if "history" not in st.session_state:
    st.session_state.history = []

# Mode selection
mode = st.selectbox(
    "Choose a Mode",
    ["Code Generator", "Code Explainer", "Bug Fixer", "Code Optimizer"]
)

# User input
user_input = st.text_area("Enter your input")

# Generate response
if st.button("Generate"):

    if mode == "Code Generator":
        prompt = f"""
        You are an expert software engineer.
        Generate clean, efficient code.

        Task:
        {user_input}
        """

    elif mode == "Code Explainer":
        prompt = f"""
        Explain the following code line by line:

        {user_input}
        """

    elif mode == "Bug Fixer":
        prompt = f"""
        Find bugs and provide corrected code:

        {user_input}
        """

    else:
        prompt = f"""
        Optimize this code and improve performance:

        {user_input}
        """

    response = llm.invoke(prompt)

    st.session_state.history.append(
        {
            "question": user_input,
            "answer": response
        }
    )

    st.subheader("Result")
    if mode == "Code Generator":
        st.code(response)
    else:
        st.write(response)

# Display history

st.subheader("Chat History")

for item in reversed(st.session_state.history):

    st.markdown("### Question")
    st.write(item["question"])

    st.markdown("### Answer")
    st.code(item["answer"])

    st.divider()