import streamlit as st
from ultralytics import YOLO
import cv2
import easyocr
import numpy as np
import os

# Load YOLO and OCR once
MODEL_PATH = "best.pt"
model = YOLO(MODEL_PATH)
reader = easyocr.Reader(['en'])

st.set_page_config(page_title="License Plate OCR", layout="wide")
st.title("🔍 Upload and Detect License Plate")

# Initialize session history if not present
if "history" not in st.session_state:
    st.session_state["history"] = []

uploaded_file = st.file_uploader("Upload an image", type=["jpg", "png", "jpeg"])

if uploaded_file:
    # Read image bytes and convert to OpenCV format
    file_bytes = np.asarray(bytearray(uploaded_file.read()), dtype=np.uint8)
    img = cv2.imdecode(file_bytes, 1)

    # Run YOLO detection
    results = model.predict(img)
    detections = []
    texts = []
    confidences = []

    for box in results[0].boxes:
        x1, y1, x2, y2 = map(int, box.xyxy[0])
        conf = float(box.conf[0])
        confidences.append(conf)

        # Crop license plate
        plate_crop = img[y1:y2, x1:x2]

        # Run EasyOCR
        ocr_results = reader.readtext(plate_crop)
        if ocr_results:
            text = " ".join([res[1] for res in ocr_results])
        else:
            text = "UNKNOWN"

        texts.append(text)
        detections.append({"ocr_text": text, "score": conf})

        # Draw bounding box with text
        cv2.rectangle(img, (x1, y1), (x2, y2), (0, 255, 0), 2)
        cv2.putText(img, text, (x1, y1 - 10), cv2.FONT_HERSHEY_SIMPLEX, 
                    0.9, (0, 255, 0), 2)

    # Convert processed image to RGB for display
    output_img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

    # Save result to session state for dashboard
    st.session_state["history"].append({
        "image": output_img,
        "detections": len(detections),
        "avg_confidence": sum(confidences)/len(confidences) if confidences else 0,
        "predictions": detections
    })

    st.success("✅ Processing complete!")
    st.image(output_img, caption=f"Detected Texts: {texts}", use_container_width=True)
