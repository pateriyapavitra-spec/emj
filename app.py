import streamlit as st
import demoji

# Download emoji database (only first time)
demoji.download_codes()

# -------------------------------
# Page Configuration
# -------------------------------
st.set_page_config(
    page_title="Emoji Toolkit",
    page_icon="😊",
    layout="wide"
)

# -------------------------------
# Custom CSS
# -------------------------------
st.markdown("""
<style>

.main{
    background-color:#f5f7fa;
}

h1{
    text-align:center;
    color:#ff4b4b;
}

.stTextArea textarea{
    font-size:18px;
}

.result{
    background:#ffffff;
    padding:20px;
    border-radius:10px;
    border-left:6px solid #ff4b4b;
    font-size:18px;
}

</style>
""", unsafe_allow_html=True)

# -------------------------------
# Title
# -------------------------------
st.title("😊 Emoji Toolkit")
st.write("### Remove, Replace and Detect Emojis Easily")

st.divider()

# -------------------------------
# Sidebar
# -------------------------------
st.sidebar.title("📌 Select Operation")

operation = st.sidebar.radio(
    "Choose",
    (
        "🗑 Remove Emojis",
        "📝 Replace with Description",
        "🔍 Detect Emojis"
    )
)

st.sidebar.markdown("---")
st.sidebar.info(
    "Made with ❤️ using Streamlit & Demoji"
)

# -------------------------------
# Text Input
# -------------------------------
text = st.text_area(
    "Enter Your Text",
    height=180,
    placeholder="Example: Hello 😊 How are you ❤️🔥"
)

# -------------------------------
# Button
# -------------------------------
if st.button("🚀 Process", use_container_width=True):

    if text.strip() == "":
        st.warning("Please enter some text.")
    else:

        if operation == "🗑 Remove Emojis":

            result = demoji.replace(text, "")

            st.success("Emojis Removed Successfully!")
            st.markdown("### Result")
            st.code(result)

        elif operation == "📝 Replace with Description":

            result = demoji.replace_with_desc(text)

            st.success("Emoji Descriptions Generated!")
            st.markdown("### Result")
            st.code(result)

        elif operation == "🔍 Detect Emojis":

            emojis = demoji.findall(text)

            st.success(f"Found {len(emojis)} Emoji(s)")

            if emojis:
                st.json(emojis)
            else:
                st.info("No emojis found.")