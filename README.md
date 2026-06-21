# License Plate Recognition using OpenCV and Tesseract OCR

## Overview

This project is a classical License Plate Recognition (LPR) system developed using Python, OpenCV, and Tesseract OCR. The system detects a vehicle's license plate from an image, extracts the plate region, preprocesses it, and recognizes the license number using Optical Character Recognition (OCR).

---

## Features

* Detects license plate using contour detection
* Extracts the license plate region
* Converts the image to grayscale
* Applies image preprocessing techniques
* Performs OCR using Tesseract
* Cleans OCR output using regular expressions
* Splits recognized text according to the Indian license plate format
* Applies pattern-aware correction for commonly confused OCR characters

---

## Technologies Used

* Python
* OpenCV
* NumPy
* Pytesseract
* Regular Expressions (re)

---

## Project Workflow

1. Read the input image
2. Convert image to grayscale
3. Apply Gaussian Blur
4. Detect edges using Canny Edge Detection
5. Find contours
6. Detect the license plate region
7. Crop and resize the plate
8. Apply image preprocessing
9. Perform OCR using Tesseract
10. Clean OCR output
11. Validate according to Indian license plate format
12. Display the final recognized license number

---

## Project Structure

```
license-plate-recognition/
│── day1.py
│── images/
│   ├── bike.jpeg
│   └── car.jpeg
│── README.md
```

---

## Future Improvements

* Improve license plate detection accuracy
* Support multiple license plate formats
* Process video streams in real time
* Integrate YOLO for object detection
* Compare Tesseract with EasyOCR

---

## Author

Ananya Singh
