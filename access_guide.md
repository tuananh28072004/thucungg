# Hướng Dẫn Lấy Link Công Cộng (Link Cộng Đồng)

Vì ứng dụng của bạn cần chạy trực tiếp trên máy tính (để kết nối SQL Server và chạy AI), chúng ta sẽ sử dụng công cụ **Ngrok** để tạo ra một "đường ống" dẫn từ máy tính của bạn ra internet.

## 🔗 Cách 1: Link nội bộ (Dùng cho điện thoại cùng Wi-Fi)
1. Mở **Command Prompt (CMD)** trên máy tính.
2. Gõ lệnh `ipconfig` và tìm dòng **IPv4 Address** (ví dụ: `192.168.1.5`).
3. Trên điện thoại, truy cập: `http://192.168.1.5:5000`.

---

## 🌐 Cách 2: Link Công Cộng (Dùng mọi lúc, mọi nơi)
Để có link `https://...` chia sẻ cho mọi người, bạn làm theo các bước sau:

### Bước 1: Tải Ngrok
1. Truy cập [ngrok.com](https://ngrok.com/download) và tải phiên bản cho Windows.
2. Giải nén file vừa tải về.

### Bước 2: Đăng ký & Cấu hình (Chỉ làm 1 lần)
1. Đăng ký tài khoản miễn phí trên Ngrok.
2. Copy mã **Authtoken** trong trang quản lý của Ngrok.
3. Mở file `ngrok.exe` vừa giải nén và gõ lệnh:
   ```bash
   ngrok config add-authtoken <MÃ_CỦA_BẠN>
   ```

### Bước 3: Tạo Link
Mỗi khi bạn muốn lấy link cộng đồng, hãy làm như sau:
1. Chạy ứng dụng Python (`python app.py`) như bình thường.
2. Mở `ngrok.exe` và gõ lệnh:
   ```bash
   ngrok http 5000
   ```
3. Ngrok sẽ hiện ra một dòng **Forwarding** có dạng:
   `https://xxxx-xxxx-xxxx.ngrok-free.app`
4. **Đây chính là link cộng đồng của bạn!** Gửi link này cho bất kỳ ai để họ truy cập vào ứng dụng trên máy của bạn.

---

> [!IMPORTANT]
> **Lưu ý:**
> - Máy tính của bạn phải đang bật và chạy `app.py` thì link mới hoạt động.
> - Link Ngrok bản miễn phí sẽ thay đổi mỗi khi bạn khởi động lại lệnh Ngrok.
