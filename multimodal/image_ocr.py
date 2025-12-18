import os
import sys
import cv2
from paddleocr import PaddleOCR

# ------------------ SUPPRESS NOISY LOGS ------------------
os.environ["FLAGS_log_level"] = "3"
os.environ["GLOG_minloglevel"] = "3"
os.environ["TF_CPP_MIN_LOG_LEVEL"] = "3"
sys.stderr = open(os.devnull, "w")

# ------------------ INIT OCR ------------------
ocr = PaddleOCR(use_angle_cls=True, lang="en")

# ------------------ IMAGE PREPROCESSING ------------------
def preprocess_image(image_path: str):
    """
    Improve OCR accuracy by cleaning the image.
    """
    img = cv2.imread(image_path)

    if img is None:
        return

    # Convert to grayscale
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    # Remove noise
    gray = cv2.medianBlur(gray, 3)

    # Adaptive threshold (handles uneven lighting)
    thresh = cv2.adaptiveThreshold(
        gray,
        255,
        cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
        cv2.THRESH_BINARY,
        11,
        2
    )

    cv2.imwrite(image_path, thresh)

# ------------------ OCR FUNCTION ------------------
def extract_text_from_image(image_path: str):
    """
    Preprocess image → OCR → return (text, confidence)
    """
    try:
        preprocess_image(image_path)
        result = ocr.ocr(image_path)
    except Exception:
        return "", 0.0

    if not result or not result[0]:
        return "", 0.0

    texts = []
    confidences = []

    for line in result[0]:
        if (
            isinstance(line, list)
            and len(line) >= 2
            and isinstance(line[1], (list, tuple))
            and len(line[1]) >= 2
        ):
            text, conf = line[1]

            if isinstance(text, str) and isinstance(conf, (float, int)):
                texts.append(text)
                confidences.append(conf)

    if not texts:
        return "", 0.0

    avg_confidence = sum(confidences) / len(confidences)
    combined_text = " ".join(texts)

    return combined_text, avg_confidence
