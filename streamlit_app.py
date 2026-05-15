import streamlit as st

st.set_page_config(page_title="자기소개", page_icon="👤", layout="centered")

st.title("👋 안녕하세요!")
st.subheader("저의 간단한 자기소개 페이지입니다.")

st.write("여기에 이름, 직업, 관심사, 목표 등을 자유롭게 작성할 수 있는 소개 템플릿을 제공합니다.")

with st.expander("📌 기본 정보"):
    st.write("- 이름: 유지민")
    st.write("- 직업/학과: 학생")
    st.write("- 거주지: 청주")

with st.expander("🎯 관심사 및 목표"):
    st.write("- 관심 분야: 영화보기, 음악듣기")
    st.write("- 목표: 초등학교 선생님 돼서 아이들 가르치기")

with st.expander("✨ 추가 소개"):
    st.write("여기에 더 자세한 자기소개, 취미, 경험, 강점 등을 자유롭게 적어보세요.")

st.markdown("---")
st.write("*위 내용을 원하는 대로 수정해서 사용하세요.*")
