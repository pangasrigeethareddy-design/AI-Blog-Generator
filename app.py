import streamlit as st

st.title("🤖 AI Blog Generator")

topic = st.text_input("Enter your blog topic")

length = st.selectbox(
    "Select Blog Length",
    ["Short", "Medium", "Long"]
)

if st.button("Generate Blog"):
    st.write("Generating blog...")
