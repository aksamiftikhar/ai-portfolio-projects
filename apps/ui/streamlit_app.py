import streamlit as st


@st.cache_resource
def load_text_inspector():
    return {
        "name": "Local Text Inspector",
        "version": "1.0",
    }


st.set_page_config(
    page_title="AI Portfolio Platform",
    page_icon="🤖",
)

text_inspector = load_text_inspector()

if "successful_inspections" not in st.session_state:
    st.session_state.successful_inspections = 0


st.title("AI Portfolio Platform")
st.write("Streamlit interface for the AI Portfolio Platform.")

st.caption(
    f"Resource: {text_inspector['name']} "
    f"v{text_inspector['version']}"
)

st.subheader("Text Inspection")

with st.form("text_inspection_form"):
    text = st.text_area(
        "Text",
        placeholder="Enter text to inspect...",
        height=180,
    )

    max_words = st.number_input(
        "Maximum words",
        min_value=1,
        max_value=1000,
        value=100,
        step=1,
    )

    submitted = st.form_submit_button("Inspect")


if submitted:
    cleaned_text = text.strip()

    if not cleaned_text:
        st.error("Text is required.")

    elif len(cleaned_text) > 5000:
        st.error("Text must contain at most 5000 characters.")

    else:
        word_count = len(cleaned_text.split())

        st.session_state.successful_inspections += 1

        st.success("Text inspected successfully.")

        st.write(f"Characters: {len(cleaned_text)}")
        st.write(f"Words: {word_count}")
        st.write(f"Maximum words requested: {max_words}")


st.metric(
    "Successful inspections",
    st.session_state.successful_inspections,
)