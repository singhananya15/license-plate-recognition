import cv2
import re
import pytesseract

pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

image_name = input("Enter image name (e.g., test0.jpeg): ")

img = cv2.imread(rf"C:\LPR Project\images\{image_name}")

if img is None:
    print("Error: Could not load image.")
    exit()

orig = img.copy()
 
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

blur = cv2.GaussianBlur(gray, (5,5), 0)

edges = cv2.Canny(blur, 50, 150)


contours, _ = cv2.findContours(edges, cv2.RETR_LIST, cv2.CHAIN_APPROX_SIMPLE)


plate = None

best_contour = None
best_area = 0


for cnt in contours:

    area = cv2.contourArea(cnt)

    if area > 1000:

        peri = cv2.arcLength(cnt, True)
        approx = cv2.approxPolyDP(cnt, 0.02 * peri, True)
        x, y, w, h = cv2.boundingRect(cnt)
        aspect_ratio = w / h

        if len(approx) == 4:

            x, y, w, h = cv2.boundingRect(cnt)
            aspect_ratio = w / h
            if aspect_ratio < 1.3:
                continue

            if area > best_area:
                best_area = area
                best_contour = cnt


if best_contour is not None:

    x, y, w, h = cv2.boundingRect(best_contour)

    plate = orig[y:y+h, x:x+w]

    plate = cv2.resize(
        plate,
        None,
        fx=6,
        fy=6,
        interpolation=cv2.INTER_CUBIC
    )

    h2, w2 = plate.shape[:2]

    plate = plate[
        int(0.08*h2):int(0.92*h2),
        int(0.03*w2):int(0.97*w2)
    ]

    cv2.rectangle(orig, (x,y), (x+w,y+h), (0,0,255), 3)
    
else:
    print("No license plate detected.")

cv2.imshow("Detected Plate", orig)

if plate is not None:

    plate_gray = cv2.cvtColor(plate, cv2.COLOR_BGR2GRAY)

    plate_gray = cv2.bilateralFilter(plate_gray, 11, 17, 17)

    plate_blur = cv2.GaussianBlur(plate_gray, (5,5), 0)

    _, plate_thresh = cv2.threshold(
        plate_blur,
        120,
        255,
        cv2.THRESH_BINARY_INV
    )

    plate_thresh = cv2.medianBlur(plate_thresh, 3)

    plate_thresh = cv2.bitwise_not(plate_thresh)

    print("Running OCR...")

    text = pytesseract.image_to_string(
        plate_thresh,
        config="--psm 6 --oem 3 -c tessedit_char_whitelist=ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"
    )

    raw = text.upper()

    clean = re.sub(r'[^A-Z0-9]', '', raw)

    print("Raw OCR:", repr(text))
    print("Cleaned OCR:", clean)

    if len(clean) >= 10:

        state = clean[0:2]
        district = clean[2:4]
        series = clean[4:6]
        number = clean[6:10]
        digit_map = {
        'O':'0',
        'S':'5',
        'T':'7',
        'G':'4',
        'B':'8',
        'I':'1',
        'Z':'2'
        }
        district = ''.join(digit_map.get(c, c) for c in district)
        number   = ''.join(digit_map.get(c, c) for c in number)

        final_plate = state + district + series + number

        print("Corrected Plate:", final_plate)
        print("Final Plate:", state, district, series, number)

    else:
        print("Plate length uncertain")

    cv2.imshow("Cropped Plate", plate)
    cv2.imshow("Plate Gray", plate_gray)
    cv2.imshow("Plate Threshold", plate_thresh)


cv2.waitKey(0)
cv2.destroyAllWindows()