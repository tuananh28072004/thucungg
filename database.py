import sqlite3
import datetime
import base64
import os

# Cấu hình SQLite - File database sẽ nằm ngay trong thư mục dự án
DB_FILE = 'pet_recognition.db'

def get_connection():
    try:
        # Connect to SQLite database file
        return sqlite3.connect(DB_FILE)
    except Exception as e:
        print(f"Lỗi kết nối SQLite: {e}")
        return None

def init_db():
    conn = get_connection()
    if conn:
        cursor = conn.cursor()
        try:
            # Tạo bảng nếu chưa tồn tại
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS RecognitionHistory (
                    Id INTEGER PRIMARY KEY AUTOINCREMENT,
                    Label TEXT, 
                    Confidence REAL,
                    Timestamp DATETIME,
                    ImageBase64 BLOB
                )
            ''')
            conn.commit()
        except Exception as e:
            print(f"Lỗi khởi tạo bảng: {e}")
        finally:
            conn.close()

def save_recognition(label, confidence, image_b64=None):
    conn = get_connection()
    if conn:
        cursor = conn.cursor()
        try:
            # Chuyển đổi chuỗi base64 thành binary
            binary_data = None
            if image_b64:
                if "," in image_b64:
                    image_b64 = image_b64.split(",")[1]
                binary_data = base64.b64decode(image_b64)

            # Lấy confidence dạng số thực (ví dụ 0.85 thay vì string "85%")
            if isinstance(confidence, str):
                confidence = float(confidence.replace('%', '')) / 100.0

            cursor.execute('''
                INSERT INTO RecognitionHistory (Label, Confidence, Timestamp, ImageBase64)
                VALUES (?, ?, ?, ?)
            ''', (label, confidence, datetime.datetime.now(), binary_data))
            conn.commit()
        except Exception as e:
            print(f"Lỗi lưu dữ liệu: {e}")
        finally:
            conn.close()

def get_history(limit=10):
    conn = get_connection()
    history = []
    if conn:
        cursor = conn.cursor()
        try:
            cursor.execute('''
                SELECT Label, Confidence, Timestamp, ImageBase64 
                FROM RecognitionHistory 
                ORDER BY Timestamp DESC
                LIMIT ?
            ''', (limit,))
            
            for row in cursor.fetchall():
                img_b64 = ""
                if row[3]:
                    img_b64 = "data:image/jpeg;base64," + base64.b64encode(row[3]).decode('utf-8')
                
                history.append({
                    'label': row[0],
                    'confidence': f"{row[1]*100:.2f}%",
                    'timestamp': row[2], # SQLite trả về string cho datetime
                    'image': img_b64
                })
        except Exception as e:
            print(f"Lỗi lấy lịch sử: {e}")
        finally:
            conn.close()
    return history

if __name__ == "__main__":
    init_db()
