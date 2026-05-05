import cv2
import os
from skimage.metrics import structural_similarity as ssim

def compare():

    base_path = os.path.dirname(os.path.abspath(__file__))

    img1_path = os.path.join(base_path, "original.png")
    img2_path = os.path.join(base_path, "test.png")

    print("Looking for:", img1_path)

    img1 = cv2.imread(img1_path)
    img2 = cv2.imread(img2_path)

    if img1 is None:
        raise Exception(f"original.png not found at {img1_path}")

    if img2 is None:
        raise Exception(f"test.png not found at {img2_path}")

    img1 = cv2.resize(img1, (800,600))
    img2 = cv2.resize(img2, (800,600))

    gray1 = cv2.cvtColor(img1, cv2.COLOR_BGR2GRAY)
    gray2 = cv2.cvtColor(img2, cv2.COLOR_BGR2GRAY)

    score, _ = ssim(gray1, gray2, full=True)

    return score * 100