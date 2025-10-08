import streamlit as st
from helper import fix_code, improve_code, optimize_code

st.title("Code Helper 🤖")
actions = st.selectbox("Select action", ["Fix", "Improve", "Optimize"])
code_input = st.text_area("Your code here...", height=300)

if st.button("Generate") and code_input:
    try:
        if code_input.strip() == "":
            st.warning("Enter some code atleast...")
        else:
            with st.spinner("Generating response..."):
                if actions == "Fix":
                    result = fix_code(code_input)
                elif actions == "Improve":
                    result = improve_code(code_input)
                elif actions == "Optimize":
                    result = optimize_code(code_input)
                st.success(result)
    except Exception as e:
        st.error(f"Error: {e}")