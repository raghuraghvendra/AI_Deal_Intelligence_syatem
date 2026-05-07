import streamlit as st
from main import analyze_deal, past_deals

st.title("🚀 AI Deal Intelligence System")

col1, col2 = st.columns(2)

# LEFT SIDE
with col1:
    st.subheader("Enter Deal")
    new_deal = st.text_area("Deal Description")

    analyze = st.button("Analyze Deal")

# RIGHT SIDE
with col2:
    st.subheader("Analysis Output")

    if analyze and new_deal:
        with st.spinner("Analyzing..."):
            result = analyze_deal(new_deal)

            st.success("Analysis Complete")
            st.write(result)

# HISTORY
st.subheader("📂 Past Deals")

for deal in past_deals:
    st.write("- ", deal[:100])