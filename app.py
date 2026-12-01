import streamlit as st
from analysis_nlp import REVIEW, REQUEST, aspects, load_model, mood, request_analysis, topics

st.set_page_config(page_title="MyTravelHelper", page_icon="🧳")
st.title("MyTravelHelper")
mode = st.radio("Loại văn bản", ["Đánh giá chuyến đi", "Yêu cầu du lịch"], horizontal=True)
review = mode == "Đánh giá chuyến đi"
with st.form("input_" + str(review)):
    text = st.text_area("Nội dung tiếng Anh", REVIEW if review else REQUEST,
                        max_chars=1500, height=110)
    submit = st.form_submit_button("Phân tích", type="primary")


@st.cache_resource
def cached_pipeline(key):
    return load_model(key)


if submit:
    if not text.strip():
        st.warning("Hãy nhập nội dung cần phân tích.")
        st.stop()
    try:
        with st.spinner("Đang phân tích. Lần đầu cần tải mô hình."):
            for key in (("sentiment", "nli") if review else ("nli", "ner")):
                cached_pipeline(key)
            if review:
                overall = mood(text)
                st.subheader("Cảm xúc chung")
                st.write(f"{overall['label']} · {overall['score']:.1%}")
                st.subheader("Cảm xúc theo khía cạnh")
                rows = aspects(text)
                if rows:
                    st.table(rows)
                else:
                    st.info("Chưa tìm thấy từ chỉ giá, dịch vụ, phòng hoặc đồ ăn.")
                st.subheader("Chủ đề được nhắc đến")
                labels = topics(text)
                if labels:
                    st.table(labels)
                else:
                    st.info("Chưa có chủ đề đạt ngưỡng 0,50.")
            else:
                result = request_analysis(text)
                st.subheader("Ý định")
                st.write(f"{result['intent']} · {result['score']:.1%}")
                st.subheader("Thực thể")
                if result["entities"]:
                    st.table(result["entities"])
                else:
                    st.info("Chưa phát hiện thực thể.")
    except (OSError, RuntimeError, ValueError) as exc:
        st.error(f"Chưa phân tích được. Kiểm tra kết nối tải mô hình và bộ nhớ. Chi tiết: {exc}")
