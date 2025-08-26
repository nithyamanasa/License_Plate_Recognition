# 🚗 License Plate Recognition using YOLOv8 & OCR

## 📌 Project Overview

This project is a **License Plate Recognition (LPR) system** that detects and recognizes vehicle license plates using **YOLOv8 (object detection)** and **OCR (text extraction)**.
It is implemented as an interactive **Streamlit web application** with a built-in dashboard to view results, bounding box images, and prediction history.

The system provides a **cost-effective and AI-driven solution** for intelligent transportation, traffic rule enforcement, and security surveillance.

## ✨ Features

* 📤 Upload vehicle images via Streamlit app
* 🔍 Detect license plates using **YOLOv8 deep learning model**
* ✂️ Crop the detected license plate region
* 📝 Extract alphanumeric text using **OCR (EasyOCR)**
* 📊 Display results with bounding boxes and confidence scores
* 🗂️ Dashboard to view session history of uploaded images, bounding box outputs, and recognized text
* 📈 Analytics for prediction trends

## 🛠️ Technologies & Tools

* **Programming Language**: Python
* **Framework**: Streamlit
* **Libraries**:

  * [Ultralytics YOLOv8](https://docs.ultralytics.com/) – License plate detection
  * [OpenCV](https://opencv.org/) – Image preprocessing
  * [EasyOCR](https://github.com/JaidedAI/EasyOCR) – Optical Character Recognition
  * [PIL (Pillow)](https://pillow.readthedocs.io/) – Image handling
* **Dataset**: Custom license plate images + pre-trained YOLOv8 weights (`best.pt` from Kaggle)
* **Hardware**: Intel i5 CPU, 8GB RAM, Windows 10

## 🚀 Workflow

1. Upload an image in the Streamlit interface
2. YOLOv8 detects the license plate region
3. Detected plate is cropped from the image
4. OCR extracts alphanumeric text from the cropped region
5. Results are displayed with bounding boxes and confidence levels
6. Prediction history is stored and visualized in the dashboard

## 📊 Applications

* Smart parking systems
* Traffic law enforcement
* Security surveillance
* Automated toll collection
* Vehicle tracking in smart cities

## 📌 Future Improvements

* Real-time video stream support
* Multi-language OCR
* Cloud deployment for scalability
* Integration with vehicle databases

## 📷 Example Output

🔲 Vehicle image with bounding box around license plate
📝 Extracted text: `AP 01 AB 1234`
📈 Confidence: `92%`

## 📚 References

* [YOLOv8 Documentation](https://docs.ultralytics.com/)
* [Streamlit Documentation](https://streamlit.io/)
* [OpenCV Documentation](https://opencv.org/)
* [EasyOCR](https://github.com/JaidedAI/EasyOCR)
