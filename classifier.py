import tensorflow as tf
from tensorflow.keras.applications.efficientnet import EfficientNetB0, preprocess_input, decode_predictions
from tensorflow.keras.preprocessing import image
import numpy as np
import io
from PIL import Image, ImageOps, ImageEnhance

# Initialize EfficientNetB0
model = EfficientNetB0(weights='imagenet')

def classify_pet(image_bytes):
    """
    Refined classifier with 'Cat-First' logic.
    Balanced for screen-on-screen detection and ImageNet dog-bias.
    """
    try:
        # 1. Balanced Preprocessing
        img = Image.open(io.BytesIO(image_bytes)).convert('RGB')
        
        # Moderate enhancement to avoid artifacts
        img = ImageEnhance.Contrast(img).enhance(1.3)
        img = ImageEnhance.Sharpness(img).enhance(1.3)
        
        # Balanced Crop: Remove 15% from edges (isolates the phone content without cutting the pet)
        width, height = img.size
        img = img.crop((width * 0.15, height * 0.15, width * 0.85, height * 0.85))
        
        img = ImageOps.fit(img, (224, 224), Image.Resampling.LANCZOS)
        
        # Preprocessing
        x = image.img_to_array(img)
        x = np.expand_dims(x, axis=0)
        x = preprocess_input(x)

        # 2. Deep Analysis (Top 50)
        preds = model.predict(x)
        decoded = decode_predictions(preds, top=50)[0]

        best_cat = None
        best_dog = None

        # Extensive Markers
        cat_keys = ['cat', 'tabby', 'siamese', 'persian', 'egyptian', 'lynx', 'tiger', 'leopard', 'kitten', 'cougar', 'angora', 'birman', 'bobtail', 'lion']
        dog_keys = ['dog', 'puppy', 'terrier', 'retriever', 'hound', 'spaniel', 'shepherd', 'beagle', 'poodle', 'corgi', 'husky', 'malamute']
        
        # Categorize results
        for i, (wnid, label, score) in enumerate(decoded):
            lbl, scr = label.lower().replace('_', ' '), float(score)
            
            is_cat = wnid.startswith('n0212') or any(k in lbl for k in cat_keys)
            is_dog = wnid.startswith('n0208') or wnid.startswith('n0209') or wnid.startswith('n0210') or wnid.startswith('n0211') or any(k in lbl for k in dog_keys)

            if is_cat:
                if best_cat is None or scr > best_cat[1]:
                    best_cat = (lbl, scr, i) # Label, Score, Rank
            elif is_dog:
                if best_dog is None or scr > best_dog[1]:
                    best_dog = (lbl, scr, i)

        # 3. 'CAT-FIRST' Decision Logic
        # If a cat is found in the top 15 results and has at least 1% confidence, we trust it over a dog
        # This fixes the issue where ImageNet's dog labels (100+) overwhelm the 7 cat labels.
        if best_cat and (best_cat[2] < 15 or best_cat[1] > 0.05):
            # Special case: if dog is EXTREMELY high (e.g. >95%) and cat is very weak, reconsider
            if best_dog and best_dog[1] > 0.95 and best_cat[1] < 0.03:
                return "Chó", float(best_dog[1])
            return "Mèo", float(best_cat[1])
            
        if best_dog:
            return "Chó", float(best_dog[1])
            
        # Fallback to general object with expanded translation
        top_name, top_score = decoded[0][1].replace('_', ' ').capitalize(), float(decoded[0][2])
        trans = {
            "Cellular phone": "Điện thoại", 
            "Hand-held computer": "Thiết bị cầm tay", 
            "T-shirt": "Áo phông", 
            "Laptop": "Máy tính", 
            "Television": "Tivi",
            "Monitor": "Màn hình",
            "Remote control": "Điều khiển",
            "Keyboard": "Bàn phím",
            "Mouse": "Chuột máy tính",
            "Coffee mug": "Cốc cà phê",
            "Backpack": "Ba lô",
            "Wallet": "Ví tiền",
            "Eyeglasses": "Kính mắt"
        }
        return trans.get(top_name, top_name), top_score
        
    except Exception as e:
        print(f"Error: {e}")
        return "Lỗi phần mềm", 0.0
