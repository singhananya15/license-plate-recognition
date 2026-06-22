# 🚗 License Plate Recognition using OpenCV and Tesseract

**Current Version:** v1.0

## 📌 Project Overview

This project implements an Automatic License Plate Recognition (ALPR) system using OpenCV and Tesseract OCR. The system detects a vehicle's license plate from an image, extracts the text using Optical Character Recognition (OCR), and formats the detected registration number.

The project demonstrates classical computer vision techniques for license plate localization and OCR-based text recognition.

---

## ✨ Features

* Detects license plates from vehicle images using contour detection.
* Performs image preprocessing to improve OCR accuracy.
* Extracts license plate text using Tesseract OCR.
* Corrects common OCR character mistakes (e.g., O → 0, I → 1).
* Formats the detected registration number.
* Displays intermediate processing steps for visualization.

---

## 🛠 Technologies Used

* Python
* OpenCV
* Tesseract OCR
* NumPy
* Regular Expressions (re)

---

## 📂 Project Structure

```
License-Plate-Recognition/
│
├── images/
│   ├── test0.jpeg
│   ├── test1.jpeg
│   ├── test2.jpeg
│   ├── test3.jpeg
│   └── test4.jpeg
│
├── license_plate_recognition.py
├── README.md
└── requirements.txt
```

---

## ⚙️ Working Pipeline

1. Read the input image.
2. Convert the image to grayscale.
3. Apply Gaussian Blur.
4. Detect edges using the Canny Edge Detector.
5. Find contours and identify the license plate region.
6. Crop the detected license plate.
7. Preprocess the cropped plate.
8. Perform OCR using Tesseract.
9. Clean and format the extracted text.
10. Display the final detected license plate.

---

## 🚀 How to Run

1. Install the required libraries:

```
pip install opencv-python pytesseract numpy
```

2. Install Tesseract OCR and update the installation path in the code if necessary.

3. Place the test image inside the `images` folder.

4. Run:

```
python license_plate_recognition.py
```

---

## 📊 Sample Results

The system successfully detects and recognizes license plates from several standard Indian vehicle images.

Example Output:

```
Raw OCR:
MH20EJ0364

Cleaned OCR:
MH20EJ0364

Final Plate:
MH 20 EJ 0364
```

---

## ⚠️ Limitations

* Works best for clear, front-facing license plates.
* Performance decreases for highly tilted or rotated plates.
* Detection accuracy may reduce for motorcycle plates and complex backgrounds.
* Supports primarily standard Indian license plate formats.

---

## 🔮 Future Improvements

* Replace contour-based detection with YOLOv8 for improved localization.
* Integrate EasyOCR for better recognition accuracy.
* Support multiple Indian license plate formats.
* Improve detection under varying lighting and viewing angles.

---

## 👩‍💻 Author

**Ananya Singh**




