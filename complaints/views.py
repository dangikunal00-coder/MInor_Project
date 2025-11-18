from django.http import JsonResponse
from tensorflow.keras.preprocessing import image
import numpy as np
import tensorflow as tf
from tensorflow.keras.applications.mobilenet_v2 import preprocess_input
import os
import io

# --- Load Model (make sure model.h5 is in ai_model folder) ---
MODEL_PATH = os.path.join(os.path.dirname(__file__), "model.h5")

try:
    model = tf.keras.models.load_model(MODEL_PATH)
    print(f"✅ Model loaded successfully from {MODEL_PATH}")
except Exception as e:
    print(f"❌ Failed to load AI model: {e}")

# --- Define class labels in the same order as during training ---
CLASS_LABELS = ["broken_streetlight", "garbage", "pothole", "water_leakage"]

# --- Define image size (must match training size) ---
IMG_HEIGHT = 128
IMG_WIDTH = 128

def predict_issue(request):
    if request.method == "POST":
        uploaded_file = request.FILES.get("file")
        if not uploaded_file:
            return JsonResponse({"error": "No file uploaded"}, status=400)

        try:
            # Read image data directly from uploaded file
            img_bytes = uploaded_file.read()
            img = image.load_img(io.BytesIO(img_bytes), target_size=(IMG_HEIGHT, IMG_WIDTH))

            # Preprocess image
            img_array = image.img_to_array(img)
            img_array = np.expand_dims(img_array, axis=0)
            img_array = preprocess_input(img_array)

            # Make prediction
            predictions = model.predict(img_array)[0]
            label_index = np.argmax(predictions)
            confidence = float(predictions[label_index])

            predicted_class = CLASS_LABELS[label_index]
            print(f"Prediction: {predicted_class}, Confidence: {confidence:.4f}")

            return JsonResponse({
                "predicted_class": predicted_class,
                "confidence": confidence
            })

        except Exception as e:
            print(f"❌ ERROR during prediction: {e}")
            return JsonResponse({"error": f"Error processing image: {e}"}, status=500)

    return JsonResponse({"error": "Invalid request method"}, status=405)
