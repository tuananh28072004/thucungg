from flask import Flask, render_template, request, jsonify
import base64
import os
from classifier import classify_pet
from database import init_db, save_recognition

app = Flask(__name__)

# Khởi tạo DB khi bắt đầu
init_db()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    data = request.get_json()
    if not data or 'image' not in data:
        return jsonify({'error': 'Không có dữ liệu ảnh'}), 400
    
    save_to_db = data.get('save', True)
    
    # Giải mã base64
    try:
        header, encoded = data['image'].split(",", 1)
        image_bytes = base64.b64decode(encoded)
        
        # Phân loại
        label, confidence = classify_pet(image_bytes)
        
        # Lưu vào SQL Server kèm ảnh base64 để hiển thị lịch sử (chỉ khi được yêu cầu)
        if save_to_db:
            save_recognition(label, confidence, data['image'])
        
        return jsonify({
            'label': label,
            'confidence': f"{confidence*100:.2f}%" if confidence > 0 else "0%",
            'saved': save_to_db
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/history')
def history():
    from database import get_history
    data = get_history(10)
    return jsonify(data)

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
