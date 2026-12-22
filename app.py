
import streamlit as st

from ai_engine import generate_ai_response


st.set_page_config(
    page_title="AI Coding Assistant",
    page_icon="💻",
    layout="wide"
)


st.title("💻 AI Coding Assistant")

st.write(
    "Generate, explain, debug and improve code "
    "with the help of Gemini AI."
)


api_key = st.secrets.get("GEMINI_API_KEY", "")

if not api_key:
    st.error("Gemini API key is missing.")
    st.stop()


task = st.selectbox(
    "Select your task",
    [
        "Generate Code",
        "Explain Code",
        "Debug Code",
        "Improve Code"
    ]
)


if task == "Generate Code":

    placeholder = (
        "Example: Create a Python calculator "
        "using functions."
    )

else:

    placeholder = (
        "Paste your Python code here..."
    )


user_input = st.text_area(
    "Enter your instruction or code",
    height=250,
    placeholder=placeholder
)


if st.button("Submit to AI", type="primary"):

    if not user_input.strip():

        st.warning("Please enter some text or code.")

    else:

        try:

            with st.spinner("Gemini is processing your request..."):

                answer = generate_ai_response(
                    task,
                    user_input,
                    api_key
                )

            st.subheader("AI Assistant Response")

            st.markdown(answer)

            st.download_button(
                "Download response",
                data=answer,
                file_name="ai_coding_response.md",
                mime="text/markdown"
            )

        except Exception as error:

            st.error(f"Something went wrong: {error}")
