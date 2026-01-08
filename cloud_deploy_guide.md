# Hướng Dẫn Đưa Ứng Dụng Lên Link (Render.com)

Tôi đã chuyển đổi ứng dụng sang sử dụng **SQLite**. Bây giờ ứng dụng của bạn là một khối thống nhất, có thể chạy ở bất cứ đâu. Để lấy được link gửi cho cộng đồng, bạn làm theo 3 bước sau:

## 📦 Bước 1: Đưa Code Lên GitHub (Chỉ cần làm 1 lần)
1. Truy cập [github.com](https://github.com/) và tạo một Repository mới (ví dụ tên: `phan-loai-thu-cung`).
2. Tải phần mềm **GitHub Desktop** về máy tính và đăng nhập.
3. Kéo thư mục dự án `phanlaoichomeo` vào GitHub Desktop và nhấn **Publish repository**.

---

## 🚀 Bước 2: Kết Nối Với Render.com
1. Truy cập [dashboard.render.com](https://dashboard.render.com/) và đăng nhập bằng tài khoản GitHub.
2. Nhấn nút **New +** -> Chọn **Web Service**.
3. Chọn Repository `phan-loai-thu-cung` bạn vừa tải lên.

### Cấu hình trên Render:
- **Name**: `thu-cung-cua-anh-tuan` (hoặc tên bất kỳ bạn thích).
- **Region**: Chọn `Singapore` (để tốc độ về Việt Nam nhanh nhất).
- **Language**: `Python 3`.
- **Branch**: `main`.
- **Build Command**: `pip install -r requirements.txt`.
- **Start Command**: `gunicorn app:app`.
- **Instance Type**: Chọn bản **Free** ($0/month).

Nhấn **Create Web Service**.

---

## 🔗 Bước 3: Lấy Link
1. Đợi khoảng 2-3 phút để Render cài đặt môi trường.
2. Khi thấy chữ **Live** màu xanh hiện lên, bạn sẽ thấy một đường link ở ngay dưới tên dự án (ví dụ: `https://thu-cung-cua-anh-tuan.onrender.com`).
3. **Đây chính là link cộng đồng của bạn!** Gửi link này cho bất kỳ ai để họ truy cập.

---

> [!TIP]
> **Ưu điểm của Render:**
> - Tự động cập nhật: Mỗi khi bạn sửa code và đẩy lên GitHub, link web sẽ tự động cập nhật theo.
> - Miễn phí hoàn toàn: Bạn không cần phải trả tiền để duy trì link này.
> - Chuyên nghiệp: Link ngắn gọn, dễ nhớ, truy cập được từ mọi nơi trên thế giới.
