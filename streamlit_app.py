import streamlit as st

st.title("🎈 My new app")
st.write(
    "Let's start building! For help and inspiration, head over to [docs.streamlit.io](https://docs.streamlit.io/)."
)
st.header("Streamlit 요소 데모")

st.subheader("텍스트 요소")
st.text("이것은 일반 텍스트입니다.")
st.markdown("**마크다운** 지원합니다!")
st.code("print('Hello, Streamlit!')", language="python")

st.subheader("입력 요소")
name = st.text_input("이름을 입력하세요:")
age = st.number_input("나이", min_value=0, max_value=120)
agree = st.checkbox("동의합니다")
color = st.selectbox("좋아하는 색상", ["빨강", "파랑", "초록"]) 

st.subheader("버튼 및 상호작용")
if st.button("클릭!"):
    st.success("버튼이 클릭되었습니다!")

st.subheader("슬라이더")
value = st.slider("값을 선택하세요", 0, 100, 50)
st.write(f"선택한 값: {value}")

st.subheader("파일 업로드")
uploaded_file = st.file_uploader("파일을 업로드하세요")
if uploaded_file:
    st.write("업로드된 파일 이름:", uploaded_file.name)

st.subheader("이미지 표시")
st.image("https://static.streamlit.io/examples/dog.jpg", caption="Streamlit 샘플 이미지")

st.subheader("데이터프레임")
import pandas as pd
df = pd.DataFrame({"A": [1, 2, 3], "B": [4, 5, 6]})
st.dataframe(df)

st.subheader("차트")
st.line_chart(df)
