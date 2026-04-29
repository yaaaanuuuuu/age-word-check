import streamlit as st

# 1. 간단한 연령별 어휘 데이터베이스 (예시 데이터)
# 실제 데이터는 교육부 권장 어휘나 발달 지표를 참고하여 확장할 수 있습니다.
word_db = {
    "3세": ["우유", "엄마", "강아지", "사과", "신발", "자다", "가다"],
    "4세": ["선생님", "놀이터", "어제", "빨간색", "친구", "그리기", "무겁다"],
    "5세": ["유치원", "질문", "차례", "약속", "도와주다", "기쁘다", "궁금하다"],
    "6세": ["초등학교", "규칙", "용기", "설명하다", "비교하다", "정확하다"],
    "7세": ["도서관", "계획", "배려", "해결하다", "정의하다", "다양하다"]
}

# 앱 제목 및 설명
st.title("🌱 우리 아이 맞춤형 어휘 확인기")
st.write("아이의 생활연령을 선택하고, 적절한 단어 수준을 확인해 보세요.")

# 2. 사이드바 - 연령 선택
age_category = st.sidebar.selectbox("생활연령을 선택하세요", list(word_db.keys()))

# 3. 메인 화면 - 연령별 추천 단어 표시
st.subheader(f"✅ {age_category} 권장 어휘 리스트")
st.write(", ".join(word_db[age_category]))

# 4. 단어 수준 체크 기능
st.divider()
st.subheader("🔍 단어 수준 체크하기")
user_input = st.text_input("확인하고 싶은 단어를 입력하세요 (예: 배려)")

if user_input:
    found_age = None
    for age, words in word_db.items():
        if user_input in words:
            found_age = age
            break
    
    if found_age:
        st.success(f"'{user_input}'은(는) **{found_age}** 수준의 단어입니다.")
    else:
        st.info(f"'{user_input}'은(는) 현재 DB에 없거나 더 높은 수준의 어휘일 수 있습니다.")

# 5. 하단 팁
st.caption("팁: 이 앱은 예시 데이터를 바탕으로 제작되었습니다. 실제 교육 현장에서는 더 많은 데이터를 추가하여 활용해 보세요!")