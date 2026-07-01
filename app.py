import streamlit as st

from dotenv import load_dotenv

from prompts import build_prompt

from ai_client import generate


st.set_page_config(
    page_title="AI SDLC Assistant",
    layout="wide"
)

st.title("🤖 AI SDLC Assistant")

st.write(
    "Generate software engineering artifacts from a product idea."
)

st.sidebar.header("About")
st.sidebar.write(
    "Built using\n"
    "• Python\n"
    "• Streamlit\n"
    "• OpenAI\n"
    "\n"
    "Purpose:\n"
    "Explore AI-assisted software engineering."
)

st.info(
    "Example: Build an online food ordering system for restaurants."
)


idea = st.text_area(
    "Describe your software idea",
    height=180
)

if st.button("Generate"):

    
    if not idea.strip():
        st.warning("Please enter a product idea.")
        st.stop()

    prompt = build_prompt(idea)

    with st.spinner("Generating SDLC artifacts..."):
        answer = generate(prompt)

    st.success("Artifacts generated successfully!")
    st.markdown(answer)

    st.download_button(
        label="Download Markdown",
        data=answer,
        file_name="sdlc_artifacts.md",
        mime="text/markdown"
    )

