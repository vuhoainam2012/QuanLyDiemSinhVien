# ==========================================================
# PROJECT: QUẢN LÝ ĐIỂM SINH VIÊN
# Người thực hiện: Vũ Hoài Nam
# MSSV: 045208007157 - STT: 31
# Công nghệ: Python, Pandas, Matplotlib, Streamlit
# ==========================================================

import pandas as pd
import matplotlib.pyplot as plt
import streamlit as st


# 1. CẤU HÌNH TRANG WEB
st.set_page_config(
    page_title="Quản lý điểm sinh viên",
    page_icon="📚",
    layout="wide"
)


# 2. NGUỒN DỮ LIỆU DUY NHẤT
DATA = {
    "Ho_ten": [
        "An", "Bình", "Chi", "Dũng", "Hà",
        "Lan", "Minh", "Nam", "Phúc", "Trang"
    ],
    "Chuyen_can": [9, 8, 10, 6, 7, 9, 5, 8, 4, 10],
    "Giua_ky":    [9, 8, 9, 6, 7, 8, 4, 7, 5, 9],
    "Cuoi_ky":    [9, 8, 9, 5, 6, 8, 4, 6, 4, 9]
}


# 3. HÀM TÍNH ĐIỂM TỔNG KẾT
def tinh_diem(df: pd.DataFrame) -> pd.DataFrame:
    """Tính điểm tổng kết theo trọng số 20%-30%-50%."""
    ket_qua = df.copy()
    ket_qua["Tong_ket"] = (
        0.2 * ket_qua["Chuyen_can"]
        + 0.3 * ket_qua["Giua_ky"]
        + 0.5 * ket_qua["Cuoi_ky"]
    ).round(2)
    return ket_qua


# 4. HÀM XẾP LOẠI
def xep_loai(diem: float) -> str:
    """Trả về xếp loại dựa trên điểm tổng kết."""
    if diem >= 8.5:
        return "Giỏi"
    elif diem >= 7.0:
        return "Khá"
    elif diem >= 5.0:
        return "Trung bình"
    return "Yếu"


# 5. HÀM TẠO BẢNG ĐIỂM HOÀN CHỈNH
def tao_bang_diem() -> pd.DataFrame:
    """Tạo DataFrame và bổ sung điểm tổng kết, xếp loại."""
    df = pd.DataFrame(DATA)
    df = tinh_diem(df)
    df["Xep_loai"] = df["Tong_ket"].apply(xep_loai)
    return df


# 6. XỬ LÝ DỮ LIỆU
df = tao_bang_diem()
diem_trung_binh = df["Tong_ket"].mean()
diem_cao_nhat = df["Tong_ket"].max()
diem_thap_nhat = df["Tong_ket"].min()
sv_cao_nhat = df.loc[df["Tong_ket"] == diem_cao_nhat, "Ho_ten"].tolist()
sv_thap_nhat = df.loc[df["Tong_ket"] == diem_thap_nhat, "Ho_ten"].tolist()
so_sinh_vien_dat = int((df["Tong_ket"] >= 5).sum())


# 7. TIÊU ĐỀ WEB APP
st.title("📚 QUẢN LÝ ĐIỂM SINH VIÊN")
st.write(
    "Ứng dụng quản lý điểm, thống kê kết quả học tập "
    "và tra cứu thông tin của 10 sinh viên."
)
st.divider()


# 8. BẢNG ĐIỂM
st.subheader("1. Bảng điểm sinh viên")
bang_hien_thi = df.rename(columns={
    "Ho_ten": "Họ tên",
    "Chuyen_can": "Chuyên cần",
    "Giua_ky": "Giữa kỳ",
    "Cuoi_ky": "Cuối kỳ",
    "Tong_ket": "Tổng kết",
    "Xep_loai": "Xếp loại"
})
st.dataframe(bang_hien_thi, use_container_width=True, hide_index=True)
st.divider()


# 9. THỐNG KÊ KẾT QUẢ
st.subheader("2. Thống kê kết quả học tập")
cot1, cot2, cot3 = st.columns(3)

with cot1:
    st.metric("Điểm trung bình lớp", f"{diem_trung_binh:.2f}")
with cot2:
    st.metric("Số sinh viên đạt", f"{so_sinh_vien_dat}/10")
with cot3:
    st.metric("Tổng số sinh viên", len(df))

st.write(
    f"🏆 **Điểm tổng kết cao nhất:** "
    f"{', '.join(sv_cao_nhat)} — {diem_cao_nhat:.2f} điểm"
)
st.write(
    f"📉 **Điểm tổng kết thấp nhất:** "
    f"{', '.join(sv_thap_nhat)} — {diem_thap_nhat:.2f} điểm"
)
st.divider()


# 10. TRA CỨU SINH VIÊN
st.subheader("3. Tra cứu điểm sinh viên")
ten_sv = st.selectbox("Chọn sinh viên cần tra cứu:", options=df["Ho_ten"].tolist())
thong_tin = df.loc[df["Ho_ten"] == ten_sv].iloc[0]

st.markdown(f"**Kết quả học tập của sinh viên: {ten_sv}**")
cot1, cot2, cot3 = st.columns(3)
with cot1:
    st.metric("Chuyên cần", f"{thong_tin['Chuyen_can']:.2f}")
with cot2:
    st.metric("Giữa kỳ", f"{thong_tin['Giua_ky']:.2f}")
with cot3:
    st.metric("Cuối kỳ", f"{thong_tin['Cuoi_ky']:.2f}")

cot4, cot5 = st.columns(2)
with cot4:
    st.metric("Tổng kết", f"{thong_tin['Tong_ket']:.2f}")
with cot5:
    st.metric("Xếp loại", thong_tin["Xep_loai"])
st.divider()


# 11. BIỂU ĐỒ MATPLOTLIB
st.subheader("4. Biểu đồ điểm tổng kết của 10 sinh viên")
fig, ax = plt.subplots(figsize=(10, 5))
bars = ax.bar(df["Ho_ten"], df["Tong_ket"], color="skyblue", edgecolor="black")

ax.set_title(
    "BIỂU ĐỒ ĐIỂM TỔNG KẾT CỦA 10 SINH VIÊN",
    fontsize=14,
    fontweight="bold"
)
ax.set_xlabel("Họ tên sinh viên")
ax.set_ylabel("Điểm tổng kết")
ax.set_ylim(0, 10)
ax.grid(axis="y", linestyle="--", alpha=0.5)
ax.set_axisbelow(True)

for bar in bars:
    diem = bar.get_height()
    ax.text(
        bar.get_x() + bar.get_width() / 2,
        diem + 0.12,
        f"{diem:.2f}",
        ha="center",
        va="bottom",
        fontsize=9
    )

fig.tight_layout()
st.pyplot(fig, use_container_width=True)
plt.close(fig)


# 12. THÔNG TIN NGƯỜI THỰC HIỆN
st.divider()
st.caption("Người thực hiện: Vũ Hoài Nam - MSSV: 045208007157 | STT: 31")
