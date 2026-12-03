import streamlit as st
import pandas as pd

st.set_page_config(page_title="Tra cứu Khách hàng", page_icon="🔎", layout="centered")

st.title("🔎 Cổng Tra cứu Đơn hàng & Ưu đãi Khách hàng")
st.write("Nhập **Mã khách hàng (Customer ID)** từ 1 đến 3900 để kiểm tra trạng thái đơn và chính sách áp dụng.")

@st.cache_data
def load_data():
    return pd.read_excel("Customer Shopping Trends Dataset.xlsx")

df = load_data()

cust_id = st.number_input("Nhập Mã khách hàng (Customer ID):", min_value=1, max_value=3900, value=1, step=1)
row = df[df['Customer ID'] == cust_id].iloc[0]

st.divider()

col1, col2, col3 = st.columns(3)
col1.metric("Sản phẩm đã mua", row['Item Purchased'])
col2.metric("Giá trị hóa đơn", f"${row['Purchase Amount (USD)']}")
col3.metric("Điểm đánh giá", f"{row['Review Rating']} ⭐")

st.write(f"**Khách hàng:** {row['Gender']}, {row['Age']} tuổi | **Khu vực:** {row['Location']} | **Đã mua:** {row['Previous Purchases']} lần ({row['Frequency of Purchases']})")

st.divider()

st.subheader("📋 Đánh giá & Hướng xử lý tại quầy")

if row['Review Rating'] < 3.0:
    st.error("🚨 **Cảnh báo đơn kém (< 3.0 sao):** Chuyển bộ phận CSKH gọi điện xin lỗi và hỗ trợ đổi trả trong 24h.")
else:
    st.success("✅ **Chất lượng đơn ổn định:** Khách hàng hài lòng với sản phẩm.")

if row['Subscription Status'] == "Yes":
    st.info("👑 **Đã có Thẻ thành viên:** Tự động miễn phí giao hàng (Free Shipping) cho mọi đơn hàng.")
elif row['Purchase Amount (USD)'] >= 75:
    st.info("🎁 **Hóa đơn đạt ngưỡng $75+:** Đủ điều kiện nhận ưu đãi Free Shipping cho đơn này. Gợi ý đăng ký thẻ thành viên.")
else:
    st.warning("💡 **Khách vãng lai (Đơn dưới $75):** Chưa đạt mức Free Shipping. Mời đăng ký thẻ thành viên nếu khách mua lặp lại thường xuyên.")
