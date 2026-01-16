import streamlit as st

st.title("Football Probability Calculator")

DxG = st.number_input("DxG (Team A xG)")
GxG = st.number_input("GxG (Team B xG)")
DxGA = st.number_input("DxGA (Team A xGA)")
GxGA = st.number_input("GxGA (Team B xGA)")

if st.button("Calculate"):
    BTTS = ((DxG + GxG) / (DxGA + GxGA) * 10) / 2
    BTTS_percent = BTTS * 10

    Over = (DxG + GxG + DxGA + GxGA) / 2
    Under = 100 - (DxG + GxG) * 15

    st.markdown(f"**BTTS Probability:** {BTTS_percent:.1f}%")

    # Over color
    if Over > 3:
        st.markdown(f"<span style='color:green'>Over: {Over:.2f}</span>", unsafe_allow_html=True)
    elif Over < 2.3:
        st.markdown(f"<span style='color:red'>Over: {Over:.2f}</span>", unsafe_allow_html=True)
    else:
        st.markdown(f"Over: {Over:.2f}")

    st.markdown(f"Under: {Under:.1f}%")
