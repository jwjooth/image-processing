import cv2
import numpy as np

def auto_straighten(image, debug=False):
    """
    Mendeteksi kemiringan gambar menggunakan Hough Transform
    dan merotasi citra agar lurus otomatis.
    
    Parameters:
        image : np.ndarray
            Input citra warna (BGR).
        debug : bool
            Jika True, akan menampilkan garis terdeteksi untuk debugging.
    
    Returns:
        rotated : np.ndarray
            Citra hasil koreksi kemiringan.
        mean_angle : float
            Sudut koreksi yang diterapkan (derajat).
    """
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    gray = cv2.GaussianBlur(gray, (3, 3), 0)
    edges = cv2.Canny(gray, 50, 150, apertureSize=3)

    lines = cv2.HoughLines(edges, 1, np.pi / 180, 120)
    if lines is None:
        return image, 0.0

    angles = []
    for rho, theta in lines[:, 0]:
        angle = (theta * 180 / np.pi) - 90
        if -45 < angle < 45:
            angles.append(angle)

    if len(angles) == 0:
        return image, 0.0

    mean_angle = float(np.mean(angles))

    if debug:
        debug_img = image.copy()
        for rho, theta in lines[:, 0]:
            a, b = np.cos(theta), np.sin(theta)
            x0, y0 = a * rho, b * rho
            x1, y1 = int(x0 + 1000 * (-b)), int(y0 + 1000 * a)
            x2, y2 = int(x0 - 1000 * (-b)), int(y0 - 1000 * a)
            cv2.line(debug_img, (x1, y1), (x2, y2), (0, 255, 0), 1)
        cv2.imshow("Detected Lines", debug_img)
        cv2.waitKey(0)
        cv2.destroyAllWindows()

    h, w = image.shape[:2]
    M = cv2.getRotationMatrix2D((w / 2, h / 2), mean_angle, 1.0)
    rotated = cv2.warpAffine(
        image, M, (w, h), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT
    )

    return rotated, mean_angle