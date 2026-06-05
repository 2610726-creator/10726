import streamlit as st

st.title("🎢 놀이기구 탑승 여부 확인기")

# 사용자로부터 키를 입력받음 (기본값 150, 최소 50, 최대 250)
height = st.number_input("키(cm)를 입력하세요:", min_value=50, max_value=250, value=150, step=1)

# 탑승 조건 분기 처리 및 결과 출력
if height < 100:
    st.error("❌ 탑승 불가 (100cm 미만)")
elif height < 130:
    st.warning("⚠️ 보호자 동행 시 탑승 가능 (100cm 이상 130cm 미만)")
elif height < 195:
    st.success("✅ 탑승 가능 (130cm 이상 195cm 미만)")
else:
    st.error("❌ 탑승 불가 (195cm 이상)")
