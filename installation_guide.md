# 📋 Installation & Setup Guide

## Complete Setup Instructions for Image Processing Suite

---

## 🚀 Quick Start (3 Steps)

### Step 1: Download Project
```bash
git clone <repository-url>
# atau download ZIP dan extract
cd image-processing-suite
```

### Step 2: Setup Environment & Install
```bash
# Create virtual environment
python -m venv venv

# Activate (Windows)
venv\Scripts\activate

# Activate (Linux/Mac)
source venv/bin/activate

# Install all dependencies
pip install -r requirements.txt
```

### Step 3: Run Application
```bash
streamlit run app.py
```

**Browser akan otomatis membuka**: `http://localhost:8501`

---

## 🔍 Detailed Setup Guide

### 1. Prerequisites Check

```bash
# Check Python version (should be 3.8+)
python --version

# Check pip version
pip --version
```

**Required**: Python 3.8, 3.9, 3.10, 3.11, or 3.12

### 2. Create Virtual Environment

#### Windows
```bash
# Create venv
python -m venv venv

# Activate
venv\Scripts\activate

# Deactivate (when done)
deactivate
```

#### Linux/macOS
```bash
# Create venv
python3 -m venv venv

# Activate
source venv/bin/activate

# Deactivate (when done)
deactivate
```

### 3. Upgrade pip & setuptools

```bash
# Windows
python -m pip install --upgrade pip setuptools

# Linux/Mac
python3 -m pip install --upgrade pip setuptools
```

### 4. Install Dependencies

#### Option A: Install from requirements.txt (RECOMMENDED)
```bash
pip install -r requirements.txt
```

#### Option B: Install manually
```bash
# Core packages
pip install streamlit>=1.35.0
pip install opencv-python>=4.10.0
pip install numpy>=1.26.0
pip install Pillow>=10.3.0
pip install matplotlib>=3.9.0

# Additional
pip install scikit-image>=0.24.0
pip install scipy>=1.13.0
pip install pandas>=2.0.0
```

### 5. Verify Installation

```bash
# Test imports
python -c "
import streamlit
import cv2
import numpy
import PIL
import matplotlib
print('✓ All packages imported successfully!')
print(f'Streamlit: {streamlit.__version__}')
print(f'OpenCV: {cv2.__version__}')
print(f'NumPy: {numpy.__version__}')
"
```

### 6. Run Application

```bash
streamlit run app.py
```

**Expected Output:**
```
  You can now view your Streamlit app in your browser.

  Local URL: http://localhost:8501
  Network URL: http://192.168.x.x:8501
```

---

## 📁 Project Structure Setup

Pastikan struktur folder seperti ini:

```
image-processing-suite/
├── app.py                          # Main application
├── requirements.txt                # Dependencies
├── README.md                       # Documentation
├── INSTALLATION_GUIDE.md           # This file
├── .gitignore                      # Git ignore file
│
└── modules/
    ├── __init__.py                 # Empty file untuk Python package
    ├── auto_straighten.py          # Auto straighten module
    ├── morphing.py                 # Morphing module
    ├── pseudo_coloring.py          # Pseudo coloring module
    └── auto_enhancement.py         # Enhancement module (NEW)
```

### Create `modules/__init__.py`
File ini harus ada agar modules dapat di-import dengan benar:

```python
# modules/__init__.py
# Empty file - marks directory as Python package
```

---

## 🐛 Troubleshooting

### ❌ Error: "ModuleNotFoundError: No module named 'cv2'"

**Solution:**
```bash
pip install opencv-python --upgrade
# atau
pip install --force-reinstall opencv-python
```

**Jika masih error**, coba:
```bash
pip uninstall opencv-python
pip uninstall opencv-contrib-python
pip install opencv-python
```

---

### ❌ Error: "ModuleNotFoundError: No module named 'modules.auto_enhancement'"

**Solution:**
1. Pastikan `modules/__init__.py` ada (file kosong)
2. Pastikan file `auto_enhancement.py` ada di folder `modules/`
3. Cek struktur folder seperti di atas
4. Restart terminal & venv

---

### ❌ Error: "streamlit command not found"

**Solution:**
1. Pastikan venv sudah di-activate
2. Reinstall streamlit:
```bash
pip install --force-reinstall streamlit
```

---

### ❌ Error: "Port 8501 already in use"

**Solution:**
```bash
# Gunakan port berbeda
streamlit run app.py --server.port 8502

# atau kill process yang menggunakan port 8501
# Windows
netstat -ano | findstr :8501
taskkill /PID <PID> /F

# Linux/Mac
lsof -i :8501
kill -9 <PID>
```

---

### ❌ Error: "Import errors after installation"

**Solution:**
1. Delete virtual environment
2. Create baru dan install ulang:
```bash
rmdir /s venv                    # Windows
rm -rf venv                      # Linux/Mac

python -m venv venv
source venv/bin/activate         # Linux/Mac / venv\Scripts\activate (Windows)
pip install --upgrade pip
pip install -r requirements.txt
```

---

### ❌ Aplikasi lambat atau crash

**Solutions:**
- Gunakan gambar resolusi lebih kecil (< 5MP)
- Disable histogram & denoise jika tidak perlu
- Increase RAM/Close other apps
- Gunakan Python 3.10+ untuk performance lebih baik

---

## 📊 Verification Checklist

Pastikan semua ini OK sebelum menjalankan app:

- [ ] Python 3.8+ installed
- [ ] Virtual environment created & activated
- [ ] All dependencies installed (`pip list | grep streamlit`)
- [ ] Project folder structure correct
- [ ] `modules/__init__.py` exists
- [ ] All module files present (auto_straighten.py, morphing.py, etc)
- [ ] App.py can be opened & read without errors
- [ ] Test import works: `python -c "from modules.auto_enhancement import auto_tuning"`

---

## 🔧 Development Setup (Advanced)

### Git Setup
```bash
# Initialize git (jika belum)
git init

# Add remote
git remote add origin <repository-url>

# Create .gitignore
echo "
venv/
__pycache__/
*.pyc
.streamlit/
*.png
*.jpg
.DS_Store
" > .gitignore
```

### IDE Recommendations
- **VSCode** + Python extension
- **PyCharm Community Edition**
- **Jupyter Notebook** (for exploration)

### Run with Debug Logging
```bash
streamlit run app.py --logger.level=debug
```

---

## 📚 Additional Resources

### Official Documentation
- [Streamlit Docs](https://docs.streamlit.io/)
- [OpenCV Docs](https://docs.opencv.org/)
- [NumPy Docs](https://numpy.org/doc/)
- [Python venv Docs](https://docs.python.org/3/library/venv.html)

### Useful Commands
```bash
# List installed packages
pip list

# Show specific package info
pip show streamlit

# Upgrade single package
pip install --upgrade streamlit

# Freeze requirements from current env
pip freeze > requirements_current.txt

# Uninstall package
pip uninstall streamlit
```

---

## 🎓 Learning Path

1. **Understand Python basics** - Variables, functions, imports
2. **Learn NumPy arrays** - Multi-dimensional array operations
3. **Understand image representation** - Pixels, channels, color spaces
4. **Study OpenCV basics** - Reading, displaying, transforming images
5. **Explore Streamlit** - Interactive components, state management
6. **Learn image processing** - Convolution, filtering, enhancement
7. **Understand project code** - How modules work together

---

## ✅ Final Verification

Run this command to ensure everything works:

```bash
python -c "
import sys
print(f'Python: {sys.version}')
import streamlit as st; print(f'Streamlit: {st.__version__}')
import cv2; print(f'OpenCV: {cv2.__version__}')
import numpy as np; print(f'NumPy: {np.__version__}')
import PIL; print(f'Pillow: {PIL.__version__}')
import matplotlib; print(f'Matplotlib: {matplotlib.__version__}')
from modules.auto_enhancement import auto_tuning; print('Modules: OK')
print('\n✓ All systems go! Ready to run: streamlit run app.py')
"
```

---

## 🎉 Success!

Jika semua OK, jalankan:
```bash
streamlit run app.py
```

Dan buka browser ke: **http://localhost:8501**

**Happy image processing! 🎨📸**

---

**Version**: 1.0  
**Last Updated**: 2025