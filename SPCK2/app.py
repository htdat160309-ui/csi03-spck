import streamlit as st
from google import genai
import os
from dotenv import load_dotenv
from system_instruction import system_instruction

# --- 1. CẤU HÌNH TRANG (PHẢI ĐẶT ĐẦU TIÊN) ---
st.set_page_config(
    page_title="Tâm An - Hỗ trợ tâm lý học đường", 
    page_icon="🌱", 
    layout="centered"
)

# --- 2. HÀM ĐỌC CSS ---
def local_css(file_name):
    try:
        with open(file_name, encoding='utf-8') as f:
            st.markdown(f'<style>{f.read()}</style>', unsafe_allow_html=True)
    except FileNotFoundError:
        # Nếu chưa có file style.css, web vẫn chạy nhưng giao diện sẽ mặc định
        pass

local_css("style.css")
load_dotenv()

# --- 3. KHỞI TẠO BIẾN & CLIENT AI ---
GEMINI_KEY = os.getenv("GEMINI_KEY")

# Khởi tạo trạng thái tin nhắn nếu chưa có
if "messages" not in st.session_state:
    st.session_state.messages = []

# --- 4. GIAO DIỆN HEADER ---
st.title("🌱 HỖ TRỢ TÂM LÝ HỌC ĐƯỜNG")
st.markdown("##### *Một không gian xanh, nhẹ nhàng để học sinh chia sẻ và thư giãn.*")

# --- 5. CHIA TABS TÍNH NĂNG (Giúp web dài và chuyên nghiệp hơn) ---
tab_chat, tab_relax, tab_info = st.tabs(["💬 Tâm sự với AI", "🧘 Thư giãn", "📚 Nguồn hỗ trợ"])

with tab_chat:
    st.markdown("""
        <div style="background-color: #fcfdf5; padding: 20px; border-radius: 15px; border-left: 8px solid #1a531f; margin-bottom: 20px;">
            <p style="color: #1a531f; font-weight: bold; margin-bottom: 5px;">⚠️ Lưu ý quan trọng:</p>
            <p style="color: #4a4a4a; font-size: 0.95rem; margin: 0;">AI chỉ hỗ trợ tinh thần bước đầu, không thay thế chuyên viên tư vấn hay bác sĩ. Nếu bạn đang gặp nguy hiểm, hãy báo ngay cho người lớn hoặc gọi số khẩn cấp.</p>
        </div>
    """, unsafe_allow_html=True)

    # Hiển thị lịch sử chat
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    # Xử lý luồng chat
    if prompt := st.chat_input("Chia sẻ điều bạn đang nghĩ hoặc cảm thấy..."):
        if not GEMINI_KEY:
            st.error("Lỗi: Thiếu GEMINI_KEY trong file .env")
            st.stop()

        # Hiển thị tin nhắn người dùng
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)

        # Gọi Model Gemini
        try:
            client = genai.Client(api_key=GEMINI_KEY)
            
            with st.chat_message("assistant"):
                message_placeholder = st.empty()
                
                # Để AI trả lời hay, chúng ta gửi cả lịch sử chat (context)
                # Chuyển đổi format messages cho phù hợp SDK mới
                response = client.models.generate_content(
                    model="gemini-2.5-flash",
                    config={"system_instruction": system_instruction},
                    contents=prompt 
                )
                
                full_response = response.text
                message_placeholder.markdown(full_response)
                
            # Lưu phản hồi vào lịch sử
            st.session_state.messages.append({"role": "assistant", "content": full_response})
            
        except Exception as e:
            st.error(f"Đã xảy ra lỗi: {e}")


with tab_relax:
    st.markdown("### 🧘 Không gian thư giãn")
    st.write("Hãy dành vài phút để hít thở sâu hoặc nghe một bản nhạc nhẹ.")
    
    with st.container():
        st.video("https://www.youtube.com/watch?v=inpok4MKVLM")
        st.caption("Hãy dành vài phút để hít thở sâu theo nhịp nhạc.")

    # # Các thẻ bài tập
    # st.markdown("""
    #     <div style="background-color: white; padding: 15px; border-radius: 15px; margin-top: 10px; border: 1px solid #e0e0e0;">
    #         <p style="font-weight: bold; color: #2e7d32; margin-bottom: 5px;">🌬️ Thở hộp 4-4-4-4</p>
    #         <p style="font-size: 0.9rem; margin: 0;">Hít vào 4s, giữ 4s, thở ra 4s, nghỉ 4s. Lặp lại 4 lần.</p>
    #     </div>
    # """, unsafe_allow_html=True)
with tab_relax:
    # ... (giữ lại phần video và bài tập cũ của bạn) ...

    st.markdown("### ✨ Các bài tập bổ trợ khác")

    # Tạo 3 cột cho 3 bài tập mới nhìn cho chuyên nghiệp
    col_ex1, col_ex2, col_ex3 = st.columns(3)

    with col_ex1:
        st.markdown("""
            <div style="background-color: #ffffff; padding: 15px; border-radius: 15px; border: 1px solid #e0e0e0; height: 220px;">
                <p style="font-weight: bold; color: #1a531f; margin-bottom: 5px;">🎵 Trị liệu âm nhạc</p>
                <p style="font-size: 0.85rem; color: #4a4a4a;">Chọn một bản nhạc không lời, nhắm mắt và cố gắng phân biệt từng loại nhạc cụ đang phát ra âm thanh.</p>
            </div>
        """, unsafe_allow_html=True)

    with col_ex2:
        st.markdown("""
            <div style="background-color: #ffffff; padding: 15px; border-radius: 15px; border: 1px solid #e0e0e0; height: 220px;">
                <p style="font-weight: bold; color: #1a531f; margin-bottom: 5px;">✍️ Viết tự do (Journaling)</p>
                <p style="font-size: 0.85rem; color: #4a4a4a;">Dành 2 phút viết liên tục tất cả những suy nghĩ trong đầu ra giấy mà không cần quan tâm đúng sai.</p>
            </div>
        """, unsafe_allow_html=True)

    with col_ex3:
        st.markdown("""
            <div style="background-color: #ffffff; padding: 15px; border-radius: 15px; border: 1px solid #e0e0e0; height: 220px;">
                <p style="font-weight: bold; color: #1a531f; margin-bottom: 5px;">🌈 Kỹ thuật 3-3-3</p>
                <p style="font-size: 0.85rem; color: #4a4a4a;">Nhìn 3 đồ vật, nghe 3 âm thanh xung quanh và cử động 3 bộ phận cơ thể (ngón tay, vai, cổ chân).</p>
            </div>
        """, unsafe_allow_html=True)

    # Thêm một mẹo nhỏ ở dưới cùng để web trông đầy đặn
    st.write("")
    st.caption("💡 Mẹo: Bạn có thể thực hiện các bài tập này bất cứ khi nào cảm thấy căng thẳng trong giờ học.")
with tab_info:
    # 3.1. Tiêu đề
    st.markdown('<p class="main-title" style="color:#1a531f; font-weight:700; font-size:1.5rem; margin-bottom:15px;">Nguồn hỗ trợ trong trường học</p>', unsafe_allow_html=True)

    # 3.2. Khung thông điệp xanh đậm (Giống Alert trong ảnh 1)
    st.info("Nếu cảm xúc quá nặng, đừng ở một mình. Việc tìm người hỗ trợ là một hành động can đảm.")

    # 3.3. Các thẻ nguồn hỗ trợ bo góc
    
    # Card 1: Người có thể nói chuyện
    st.markdown("""
    <div class="content-card">
        <p class="card-title">Người có thể nói chuyện</p>
        <ul style="padding-left: 20px; color: #1a531f;">
            <li>Giáo viên chủ nhiệm hoặc giáo viên bạn tin tưởng</li>
            <li>Chuyên viên tư vấn học đường</li>
            <li>Phụ huynh, người giám hộ hoặc người thân đáng tin cậy</li>
            <li>Bạn thân có khả năng lắng nghe và giúp bạn tìm người lớn</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)

    # Card 2: Khi cần hỗ trợ khẩn cấp
    st.markdown("### 🚨 Khi cần hỗ trợ khẩn cấp")
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
            <div style="background-color: #fff5f5; padding: 15px; border-radius: 15px; text-align: center; border: 1px solid #feb2b2;">
                <p style="color: #c53030; font-weight: bold; margin: 0;">📞 Bảo vệ trẻ em</p>
                <h2 style="color: #c53030; margin: 5px 0;">111</h2>
            </div>
        """, unsafe_allow_html=True)
        
    with col2:
        st.markdown("""
            <div style="background-color: #fff5f5; padding: 15px; border-radius: 15px; text-align: center; border: 1px solid #feb2b2;">
                <p style="color: #c53030; font-weight: bold; margin: 0;">🚑 Cấp cứu y tế</p>
                <h2 style="color: #c53030; margin: 5px 0;">115</h2>
            </div>
        """, unsafe_allow_html=True)



    # 3.4. Mẫu câu (Nâng cấp Expander)
    with st.expander("Mẫu câu để bắt đầu nói chuyện", expanded=True):
        st.markdown("""
        1. Em đang gặp một chuyện khiến em rất khó chịu, thầy/cô có thể nghe em nói một chút được không?
        2. Con không biết phải xử lý cảm xúc này thế nào, con cần người lớn giúp.
        3. Mình không ổn lắm, bạn có thể đi cùng mình gặp giáo viên tư vấn không?
        """)


# --- 6. FOOTER ---
st.divider()
st.caption("© 2026 - Dự án hỗ trợ cộng đồng của Huỳnh Tấn Đạt")