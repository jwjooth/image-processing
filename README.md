# 🌀 Image Processing Suite — Advanced Mode
**Auto Straighten + Enhancement + Morphing + Pseudo Coloring**

> **Mata Kuliah**: Image Processing  
> **Penulis**: JORDAN THEOVANDY 23K10018, NJO DARREN GAVRIEL VS 23K10011, JOHAN JULIUS RUMAHORBO 23K100533  
> **Institusi**: Universitas Katolik Soegijapranata – Teknik Informatika  
> **Bahasa Pemrograman**: Python (OpenCV, NumPy, Matplotlib, Streamlit)

---

## 🎯 Tujuan Aplikasi
Aplikasi ini dibuat untuk **memberikan suite lengkap pemrosesan citra** dengan fitur-fitur canggih termasuk:
- Koreksi kemiringan otomatis menggunakan Hough Transform
- **Auto Enhancement** dengan 6 metode berbeda untuk meningkatkan kualitas gambar
- Transformasi geometris (rotasi dan scaling)
- Pseudo coloring dengan 12 palet warna
- Animasi morphing untuk transisi halus
- Analisis histogram dan metadata detail

---

## ⚙️ Fitur Utama

| Fitur | Deskripsi |
|-------|------------|
| 🔄 **Auto Straighten** | Deteksi dan koreksi kemiringan otomatis dengan Hough Transform |
| ✨ **Auto Enhancement** | 6 metode: CLAHE, Histogram Eq, Gamma, Bilateral, Unsharp Mask |
| 🌀 **Rotation & Scaling** | Kontrol interaktif rotasi dan zoom dengan berbagai interpolation |
| 🎨 **Pseudo Coloring** | 12 palet warna: JET, HOT, COOL, RAINBOW, dll |
| ✨ **Morphing Animation** | Transisi halus antara before & after dengan slider kontrol |
| 📊 **Histogram Analysis** | Analisis distribusi RGB dengan visualisasi real-time |
| 📋 **Image Statistics** | Metadata resolusi, brightness, dan informasi transformasi |
| 💾 **Export Result** | Unduh hasil transformasi dalam format PNG |

---

## 📊 Metode Enhancement Detail

### 1. **CLAHE (Contrast Limited Adaptive Histogram Equalization)**
- Meningkatkan kontras secara adaptif per region
- Cocok untuk gambar dengan pencahayaan tidak merata
- Parameter: Clip Limit (1.0-5.0), Tile Size (4-16)

### 2. **Histogram Equalization**
- Peningkatan kontras global
- Meningkatkan detail pada gambar dengan dynamic range rendah
- Metode otomatis tanpa parameter

### 3. **Gamma Correction**
- Adjustment brightness
- Gamma < 1.0 → lebih terang
- Gamma > 1.0 → lebih gelap
- Parameter: Gamma Value (0.5-2.5)

### 4. **Bilateral Filter**
- Noise reduction dengan edge preservation
- Cocok untuk smoothing tanpa blur tepi
- Parameter: Diameter, Sigma Color, Sigma Space

### 5. **Unsharp Mask**
- Sharpening untuk meningkatkan ketajaman detail
- Berbasis Gaussian blur
- Parameter: Sigma (0.5-3.0), Strength (0.5-3.0)

### 6. **None**
- Tidak ada enhancement, gunakan gambar asli

---

## 🧱 Struktur Proyek

```
project/
│
├─ app.py                          # Main Streamlit Application
├─ requirements.txt                # Python Dependencies
├─ README.md                       # Project Documentation
│
└─ modules/
    ├─ __init__.py
    ├─ auto_straighten.py         # Auto straightening module
    ├─ morphing.py                # Image morphing module
    ├─ pseudo_coloring.py         # Pseudo coloring module
    └─ auto_enhancement.py        # NEW: Auto enhancement module
```

---

## 💻 Instalasi & Menjalankan Aplikasi

### 1. **Persiapan Environment**
```bash
# Clone atau download project
cd image-processing-suite

# Buat virtual environment (opsional tapi recommended)
python -m venv .venv

# Aktivasi virtual environment
# Windows:
.venv\Scripts\activate
# Linux/Mac:
source .venv/bin/activate
```

### 2. **Install Dependencies**
```bash
pip install -r requirements.txt
```

### 3. **Jalankan Aplikasi**
```bash
streamlit run app.py
```

### 4. **Akses di Browser**
```
http://localhost:8501
```

---

## 🎮 Panduan Penggunaan

### **Step 1: Upload Gambar**
1. Klik **"📁 Upload gambar"** di sidebar
2. Pilih file PNG atau JPG dari komputer Anda

### **Step 2: Pilih Transformasi**
Gunakan 4 tab di sidebar untuk mengatur:
- **🔄 Auto Straighten**: Aktifkan untuk koreksi kemiringan otomatis
- **✨ Enhancement**: Pilih metode enhancement & atur parameter
- **🌀 Rotation & Scale**: Atur sudut rotasi dan zoom level
- **🎨 Coloring**: Pilih pseudo coloring colormap

### **Step 3: Preview Hasil**
- Lihat perbandingan gambar original vs hasil transformasi
- Analisis histogram RGB untuk kedua gambar
- Lihat statistik gambar (resolusi, brightness, ukuran)

### **Step 4: Animasi Morphing**
- Geser slider untuk melihat transisi halus
- Alpha 0.0 = gambar asli, 1.0 = hasil transformasi

### **Step 5: Simpan Hasil**
- Klik **"💾 Simpan hasil (PNG)"**
- File siap diunduh

---

## 📐 Penjelasan Teknis

### **Auto Straighten (Hough Transform)**
```python
# Deteksi garis menggunakan Hough Transform
lines = cv2.HoughLines(edges, 1, np.pi/180, 120)

# Extract angle dari setiap garis
# Filter angle antara -45° hingga 45°

# Hitung rata-rata angle
mean_angle = np.mean(angles)

# Rotate gambar sesuai mean_angle
```

### **CLAHE Enhancement**
```python
# Konversi BGR → LAB color space
# Apply CLAHE hanya pada channel L (Lightness)
# Preserve channel a dan b (color information)
# Konversi kembali ke BGR
```

### **Morphing Algorithm**
```python
# Linear blending antar 2 gambar
morphed = img1 * (1 - alpha) + img2 * alpha
# alpha = 0.0 → img1
# alpha = 1.0 → img2
```

---

## 🔧 Troubleshooting

### **Error: ModuleNotFoundError**
```bash
# Pastikan semua dependencies terinstall
pip install -r requirements.txt

# Verify instalasi
python -c "import cv2; import streamlit; print('OK')"
```

### **Gambar tidak bisa di-upload**
- Periksa format file (harus PNG/JPG)
- Ukuran file harus < 200MB
- Gunakan gambar dengan resolusi reasonable (< 8000x8000px)

### **Aplikasi sangat lambat**
- Reduce resolusi input gambar
- Gunakan interpolation "Linear" atau "Nearest"
- Disable histogram jika tidak diperlukan

---

## 📚 Referensi & Teori

### **Hough Transform**
- Deteksi garis/bentuk dalam citra
- Robust terhadap noise dan partial occlusion
- Reference: Hough, P.V.C. (1962)

### **CLAHE (Adaptive Histogram Equalization)**
- Membagi gambar menjadi tiles
- Apply histogram equalization lokal
- Reference: Zurita-Valencia et al.

### **Bilateral Filter**
- Edge-preserving smoothing
- Kombinasi spatial dan range kernels
- Reference: Tomasi & Manduchi (1998)

### **Gamma Correction**
- Non-linear brightness adjustment
- Formula: I_out = I_in^(1/gamma)
- Berguna untuk kompensasi sensor/display

---

## 📝 Lisensi & Atribusi

**Penulis**:
- JORDAN THEOVANDY (23K10018)
- NJO DARREN GAVRIEL VS (23K10011)
- JOHAN JULIUS RUMAHORBO (23K100533)

**Institusi**: Universitas Katolik Soegijapranata, Program Studi Teknik Informatika

**Mata Kuliah**: Image Processing (PR-xxx)

---

## 🤝 Support & Kontribusi

Untuk pertanyaan, bug reports, atau saran improvement:
- Hubungi tim pengembang
- Lihat dokumentasi OpenCV: https://docs.opencv.org/
- Streamlit Docs: https://docs.streamlit.io/

---

**Last Updated**: November 2024  
**Version**: 2.0 (Advanced Mode with Enhancement)