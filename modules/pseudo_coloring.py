"""
Pseudo Coloring Module
Author: jowjo
Institution: UNIKA Soegijapranata - Teknik Informatika

Modul untuk mengaplikasikan pseudo coloring (false color) pada gambar grayscale
"""

import cv2
import numpy as np


def apply_pseudo_coloring(image, colormap="JET"):
    """
    Mengaplikasikan pseudo coloring pada gambar.
    
    Parameters:
    -----------
    image : numpy.ndarray
        Input image (BGR atau Grayscale)
    colormap : str
        Nama colormap yang akan digunakan
        Options: "JET", "HOT", "COOL", "HSV", "RAINBOW", "OCEAN", 
                 "AUTUMN", "WINTER", "SPRING", "SUMMER", "BONE", "PINK"
    
    Returns:
    --------
    colored_image : numpy.ndarray
        Gambar dengan pseudo coloring (BGR format)
    """
    
    # Konversi ke grayscale jika input berwarna
    if len(image.shape) == 3:
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    else:
        gray = image.copy()
    
    # Mapping colormap string ke OpenCV constant
    colormap_dict = {
        "JET": cv2.COLORMAP_JET,
        "HOT": cv2.COLORMAP_HOT,
        "COOL": cv2.COLORMAP_COOL,
        "HSV": cv2.COLORMAP_HSV,
        "RAINBOW": cv2.COLORMAP_RAINBOW,
        "OCEAN": cv2.COLORMAP_OCEAN,
        "AUTUMN": cv2.COLORMAP_AUTUMN,
        "WINTER": cv2.COLORMAP_WINTER,
        "SPRING": cv2.COLORMAP_SPRING,
        "SUMMER": cv2.COLORMAP_SUMMER,
        "BONE": cv2.COLORMAP_BONE,
        "PINK": cv2.COLORMAP_PINK,
    }
    
    # Apply colormap
    colormap_cv = colormap_dict.get(colormap, cv2.COLORMAP_JET)
    colored_image = cv2.applyColorMap(gray, colormap_cv)
    
    return colored_image


def apply_custom_pseudo_coloring(image, color_ranges):
    """
    Mengaplikasikan pseudo coloring custom dengan rentang warna tertentu.
    
    Parameters:
    -----------
    image : numpy.ndarray
        Input image (BGR atau Grayscale)
    color_ranges : list of tuples
        List berisi (threshold, (B, G, R))
        Contoh: [(64, (255, 0, 0)), (128, (0, 255, 0)), (192, (0, 0, 255))]
    
    Returns:
    --------
    colored_image : numpy.ndarray
        Gambar dengan custom pseudo coloring (BGR format)
    """
    
    # Konversi ke grayscale jika input berwarna
    if len(image.shape) == 3:
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    else:
        gray = image.copy()
    
    h, w = gray.shape
    colored_image = np.zeros((h, w, 3), dtype=np.uint8)
    
    # Sort color ranges by threshold
    color_ranges = sorted(color_ranges, key=lambda x: x[0])
    
    # Apply colors based on intensity ranges
    for i, (threshold, color) in enumerate(color_ranges):
        if i == 0:
            mask = gray < threshold
        elif i == len(color_ranges) - 1:
            mask = gray >= color_ranges[i-1][0]
        else:
            mask = (gray >= color_ranges[i-1][0]) & (gray < threshold)
        
        colored_image[mask] = color
    
    return colored_image


def apply_thermal_coloring(image):
    """
    Mengaplikasikan thermal/heat map coloring.
    Biru (dingin) -> Hijau -> Kuning -> Merah (panas)
    
    Parameters:
    -----------
    image : numpy.ndarray
        Input image (BGR atau Grayscale)
    
    Returns:
    --------
    colored_image : numpy.ndarray
        Gambar dengan thermal coloring (BGR format)
    """
    
    color_ranges = [
        (64, (255, 0, 0)),      # Blue (cold)
        (128, (0, 255, 0)),     # Green
        (192, (0, 255, 255)),   # Yellow
        (256, (0, 0, 255))      # Red (hot)
    ]
    
    return apply_custom_pseudo_coloring(image, color_ranges)


def apply_medical_coloring(image):
    """
    Mengaplikasikan medical imaging coloring (sering digunakan di radiologi).
    
    Parameters:
    -----------
    image : numpy.ndarray
        Input image (BGR atau Grayscale)
    
    Returns:
    --------
    colored_image : numpy.ndarray
        Gambar dengan medical coloring (BGR format)
    """
    
    color_ranges = [
        (51, (128, 0, 0)),      # Dark Blue
        (102, (255, 0, 0)),     # Blue
        (153, (255, 128, 0)),   # Cyan
        (204, (0, 255, 255)),   # Yellow
        (256, (0, 0, 255))      # Red
    ]
    
    return apply_custom_pseudo_coloring(image, color_ranges)


def get_available_colormaps():
    """
    Mengembalikan list colormap yang tersedia.
    
    Returns:
    --------
    colormaps : list
        List nama colormap yang tersedia
    """
    return [
        "JET", "HOT", "COOL", "HSV", "RAINBOW", "OCEAN",
        "AUTUMN", "WINTER", "SPRING", "SUMMER", "BONE", "PINK"
    ]