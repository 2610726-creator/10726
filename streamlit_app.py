import streamlit as st

height = st.number_input('키:', step=1)

if height < 100:
    st.write("탑승 불가")
elif height < 130:
    st.write("보호자 동행시 탑승 가능")
elif height < 195:
    st.write("탑승 가능")
else:
    st.write("탑승 불가")