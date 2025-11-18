"""
Auto Enhancement Module
Author: JORDAN THEOVANDY, NJO DARREN GAVRIEL VS, JOHAN JULIUS RUMAHORBO
Institution: UNIKA Soegijapranata - Teknik Informatika

Modul untuk automatic image enhancement dengan berbagai metode
"""

import cv2
import numpy as np


def apply_clahe(image, clip_limit=2.0, tile_size=8):
    """
    Contrast Limited Adaptive Histogram Equalization (CLAHE)
    untuk meningkatkan kontras citra secara adaptif.
    
    Parameters:
    -----------
    image : numpy.ndarray
        Input image (BGR)
    clip_limit : float
        Batas clipping untuk histogram (default: 2.0)
    tile_size : int
        Ukuran tile untuk processing (default: 8)
    
    Returns:
    --------
    enhanced : numpy.ndarray
        Gambar hasil CLAHE enhancement (BGR format)
    """
    lab = cv2.cvtColor(image, cv2.COLOR_BGR2LAB)
    l, a, b = cv2.split(lab)
    
    clahe = cv2.createCLAHE(clipLimit=clip_limit, tileGridSize=(tile_size, tile_size))
    l_enhanced = clahe.apply(l)
    
    lab_enhanced = cv2.merge((l_enhanced, a, b))
    enhanced = cv2.cvtColor(lab_enhanced, cv2.COLOR_LAB2BGR)
    
    return enhanced


def apply_histogram_equalization(image):
    """
    Histogram Equalization untuk peningkatan kontras global.
    
    Parameters:
    -----------
    image : numpy.ndarray
        Input image (BGR)
    
    Returns:
    --------
    enhanced : numpy.ndarray
        Gambar hasil histogram equalization (BGR format)
    """
    lab = cv2.cvtColor(image, cv2.COLOR_BGR2LAB)
    l, a, b = cv2.split(lab)
    
    l_enhanced = cv2.equalizeHist(l)
    
    lab_enhanced = cv2.merge((l_enhanced, a, b))
    enhanced = cv2.cvtColor(lab_enhanced, cv2.COLOR_LAB2BGR)
    
    return enhanced


def apply_gamma_correction(image, gamma=1.0):
    """
    Gamma Correction untuk adjustment brightness.
    Gamma < 1.0 = lebih terang, Gamma > 1.0 = lebih gelap
    
    Parameters:
    -----------
    image : numpy.ndarray
        Input image (BGR)
    gamma : float
        Gamma value (default: 1.0 = no change)
    
    Returns:
    --------
    enhanced : numpy.ndarray
        Gambar hasil gamma correction (BGR format)
    """
    inv_gamma = 1.0 / gamma
    table = np.array([((i / 255.0) ** inv_gamma) * 255 for i in np.arange(0, 256)]).astype(np.uint8)
    enhanced = cv2.LUT(image, table)
    
    return enhanced


def apply_brightness_contrast(image, brightness=0, contrast=1.0):
    """
    Brightness dan Contrast adjustment.
    
    Parameters:
    -----------
    image : numpy.ndarray
        Input image (BGR)
    brightness : int
        Nilai brightness (-100 hingga 100)
    contrast : float
        Nilai contrast (0.5 hingga 3.0)
    
    Returns:
    --------
    enhanced : numpy.ndarray
        Gambar hasil adjustment (BGR format)
    """
    enhanced = cv2.convertScaleAbs(image, alpha=contrast, beta=brightness)
    return enhanced


def apply_unsharp_mask(image, sigma=1.0, strength=1.0):
    """
    Unsharp Mask untuk sharpening citra.
    
    Parameters:
    -----------
    image : numpy.ndarray
        Input image (BGR)
    sigma : float
        Standar deviasi Gaussian blur
    strength : float
        Kekuatan sharpening (default: 1.0)
    
    Returns:
    --------
    enhanced : numpy.ndarray
        Gambar hasil sharpening (BGR format)
    """
    blurred = cv2.GaussianBlur(image, (0, 0), sigma)
    enhanced = cv2.addWeighted(image, 1.0 + strength, blurred, -strength, 0)
    enhanced = np.clip(enhanced, 0, 255).astype(np.uint8)
    
    return enhanced


def apply_bilateral_filter(image, diameter=9, sigma_color=75, sigma_space=75):
    """
    Bilateral Filter untuk noise reduction dengan edge preservation.
    
    Parameters:
    -----------
    image : numpy.ndarray
        Input image (BGR)
    diameter : int
        Diameter pixel neighborhood
    sigma_color : float
        Filter sigma dalam color space
    sigma_space : float
        Filter sigma dalam coordinate space
    
    Returns:
    --------
    enhanced : numpy.ndarray
        Gambar hasil bilateral filtering (BGR format)
    """
    enhanced = cv2.bilateralFilter(image, diameter, sigma_color, sigma_space)
    return enhanced


def apply_morphological_enhance(image, kernel_size=5, operation='gradient'):
    """
    Morphological operations untuk enhancement.
    
    Parameters:
    -----------
    image : numpy.ndarray
        Input image (BGR)
    kernel_size : int
        Ukuran kernel (default: 5)
    operation : str
        Operasi morphological: 'gradient', 'close', 'open'
    
    Returns:
    --------
    enhanced : numpy.ndarray
        Gambar hasil morphological operation (BGR format)
    """
    kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (kernel_size, kernel_size))
    
    if operation == 'gradient':
        enhanced = cv2.morphologyEx(image, cv2.MORPH_GRADIENT, kernel)
    elif operation == 'close':
        enhanced = cv2.morphologyEx(image, cv2.MORPH_CLOSE, kernel)
    elif operation == 'open':
        enhanced = cv2.morphologyEx(image, cv2.MORPH_OPEN, kernel)
    else:
        enhanced = image
    
    return enhanced


def auto_enhancement(image, method='clahe'):
    """
    Automatic Image Enhancement dengan berbagai metode pilihan.
    
    Parameters:
    -----------
    image : numpy.ndarray
        Input image (BGR)
    method : str
        Metode enhancement: 'clahe', 'histogram', 'gamma', 'bilateral', 'unsharp'
    
    Returns:
    --------
    enhanced : numpy.ndarray
        Gambar hasil enhancement (BGR format)
    """
    if method == 'clahe':
        return apply_clahe(image, clip_limit=2.0, tile_size=8)
    elif method == 'histogram':
        return apply_histogram_equalization(image)
    elif method == 'gamma':
        return apply_gamma_correction(image, gamma=1.2)
    elif method == 'bilateral':
        return apply_bilateral_filter(image, diameter=9, sigma_color=75, sigma_space=75)
    elif method == 'unsharp':
        return apply_unsharp_mask(image, sigma=1.0, strength=1.0)
    else:
        return image


def get_enhancement_methods():
    """
    Mengembalikan list enhancement methods yang tersedia.
    
    Returns:
    --------
    methods : list
        List nama metode enhancement
    """
    return [
        'None',
        'CLAHE (Adaptive)',
        'Histogram Equalization',
        'Gamma Correction',
        'Bilateral Filter',
        'Unsharp Mask'
    ]


def get_enhancement_descriptions():
    """
    Mengembalikan deskripsi untuk setiap metode enhancement.
    
    Returns:
    --------
    descriptions : dict
        Dictionary berisi deskripsi setiap metode
    """
    return {
        'None': 'Tidak ada enhancement',
        'CLAHE (Adaptive)': 'Contrast Limited Adaptive Histogram Equalization - Meningkatkan kontras secara adaptif',
        'Histogram Equalization': 'Global histogram equalization - Meningkatkan kontras keseluruhan',
        'Gamma Correction': 'Brightness adjustment dengan gamma correction',
        'Bilateral Filter': 'Noise reduction dengan edge preservation',
        'Unsharp Mask': 'Sharpening untuk meningkatkan detail citra'
    }
