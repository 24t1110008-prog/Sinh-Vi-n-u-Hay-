import streamlit as st

# Cấu hình hiển thị trang
st.set_page_config(
    page_title="Cyber Student Predictor",
    page_icon="🎓",
    layout="centered",
)

# Hàm nạp file CSS bên ngoài
def local_css(file_name):
    with open(file_name, "r", encoding="utf-8") as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

local_css("style.css")

# Tiêu đề ứng dụng Cyberpunk
st.markdown("<h1 class='main-title'>🎓 Student Pass Prediction</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center; color: #94A3B8; font-size: 16px; margin-bottom: 35px; font-weight: 500;'>Hệ thống phân tích dữ liệu & dự đoán kết quả học tập AI</p>", unsafe_allow_html=True)

# Khởi tạo bố cục 2 cột cân đối
col1, col2 = st.columns([6, 4], gap="large")

with col1:
    st.markdown("<h3 style='font-size: 18px; font-weight: 700; margin-bottom: 15px;'>📊 DỮ LIỆU HỆ THỐNG</h3>", unsafe_allow_html=True)
    
    with st.container(border=True):
        st.markdown("<span style='color: #00F2FE; font-weight: 700; font-size: 15px;'>⏳ Thời gian & Chuyên cần</span>", unsafe_allow_html=True)
        st.write("")
        study_hours = st.slider("Số giờ học hàng tuần (Study Hours)", 0.0, 10.0, 2.0, 0.5)
        attendance = st.slider("Tỷ lệ đi học thực tế (Attendance %)", 0, 100, 70, 1)
        
    st.write("") 
    
    with st.container(border=True):
        st.markdown("<span style='color: #00F2FE; font-weight: 700; font-size: 15px;'>📝 Điểm số thành phần</span>", unsafe_allow_html=True)
        st.write("")
        assignment_score = st.slider("Điểm bài tập (Assignment)", 0.0, 10.0, 5.0, 0.25)
        midterm_score = st.slider("Điểm thi giữa kỳ (Midterm)", 0.0, 10.0, 5.0, 0.25)

with col2:
    st.markdown("<h3 style='font-size: 18px; font-weight: 700; margin-bottom: 15px;'>🔮 PHÂN TÍCH KẾT QUẢ</h3>", unsafe_allow_html=True)
    st.write("")
    
    predict_btn = st.button("🚀 KÍCH HOẠT DỰ ĐOÁN", use_container_width=True)
    
    if predict_btn:
        total = (study_hours * 2 + attendance * 0.05 + assignment_score + midterm_score)
        
        # Khu vực hiển thị điểm số quy đổi phát sáng
        st.metric(label="Tổng điểm hệ 35 quy đổi", value=f"{total:.2f} pts")
        
        st.write("")
        if total >= 15:
            st.balloons()
            st.markdown("<h3 style='color: #34D399; font-weight: 800;'>✅ ĐẬU (PASS)</h3>", unsafe_allow_html=True)
            st.markdown(
                """
                <div class='result-box-pass'>
                    ⚡ <b>Hệ thống xác nhận:</b> Chỉ số học tập đạt tiêu chuẩn tối thiểu. Sinh viên đủ điều kiện vượt qua học phần an toàn.
                </div>
                """, 
                unsafe_allow_html=True
            )
        else:
            st.markdown("<h3 style='color: #F87171; font-weight: 800;'>❌ RỚT (FAIL)</h3>", unsafe_allow_html=True)
            st.markdown(
                """
                <div class='result-box-fail'>
                    ⚠️ <b>Cảnh báo hệ thống:</b> Tổng điểm quy đổi chưa đạt ngưỡng quy định (15/35đ). Sinh viên cần tăng cường thời gian tự học.
                </div>
                """, 
                unsafe_allow_html=True
            )