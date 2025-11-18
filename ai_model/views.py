from django.http import JsonResponse
from tensorflow.keras.preprocessing import image
import numpy as np
import tensorflow as tf
from tensorflow.keras.applications.mobilenet_v2 import preprocess_input
import os
import io

# --- Load Model (handle multi-input safely) ---
# --- Load Model Safely ---
print("🟢 ai_model/views.py imported successfully!")


MODEL_PATH = os.path.join(os.path.dirname(__file__), "model.h5")

try:
    model = tf.keras.models.load_model(MODEL_PATH, compile=False)
    print(f"✅ Model loaded successfully from {MODEL_PATH}")
except Exception as e:
    print(f"⚠️ Failed to load AI model: {e}")
    print("🚨 Using dummy prediction until model is fixed.")
    model = None


# --- Class Labels (order must match training) ---
CLASS_LABELS = ["broken_streetlight", "garbage", "pothole", "water_leakage"]
IMG_HEIGHT = 128
IMG_WIDTH = 128

def predict_issue(request):
    if model is None:
        print("⚙️ Using dummy AI prediction.")
        return JsonResponse({
            "predicted_class": "unknown",
            "confidence": 0.0
    })

    if request.method == "POST":
        if model is None:
            return JsonResponse({"error": "AI model not loaded"}, status=500)

        uploaded_file = request.FILES.get("file")
        if not uploaded_file:
            return JsonResponse({"error": "No file uploaded"}, status=400)

        try:
            img = image.load_img(io.BytesIO(uploaded_file.read()), target_size=(IMG_HEIGHT, IMG_WIDTH))
            img_array = image.img_to_array(img)
            img_array = np.expand_dims(img_array, axis=0)
            processed_img_array = preprocess_input(img_array)

            # Some models return multiple outputs; handle safely
            preds = model.predict(processed_img_array)
            if isinstance(preds, list):
                preds = preds[0]  # Take first output if multiple

            label_index = np.argmax(preds)
            confidence = float(preds[label_index])
            predicted_class = CLASS_LABELS[label_index]

            print(f"Prediction: {predicted_class}, Confidence: {confidence:.4f}")

            return JsonResponse({
                "predicted_class": predicted_class,
                "confidence": confidence
            })

        except Exception as e:
            print(f"❌ ERROR during prediction: {e}")
            return JsonResponse({"error": str(e)}, status=500)

    return JsonResponse({"error": "Invalid request method"}, status=405)
