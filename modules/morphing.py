import cv2
import numpy as np

def morph_images(img1, img2, alpha):
    """
    Membuat efek transisi (morph) antara dua gambar.
    
    Parameters:
        img1 : np.ndarray
            Gambar awal (BGR)
        img2 : np.ndarray
            Gambar akhir (BGR)
        alpha : float
            Nilai blending (0.0–1.0). 0.0 = gambar awal, 1.0 = gambar akhir.
    
    Returns:
        morphed : np.ndarray
            Gambar hasil blending linear.
    """
    if img1.shape != img2.shape:
        img2 = cv2.resize(img2, (img1.shape[1], img1.shape[0]))

    beta = 1.0 - alpha
    morphed = cv2.addWeighted(img1, beta, img2, alpha, 0)
    return morphed