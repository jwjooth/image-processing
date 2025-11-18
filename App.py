import streamlit as st
import numpy as np
import cv2
from PIL import Image
import io
import matplotlib.pyplot as plt
from modules.auto_straighten import auto_straighten
from modules.morphing import morph_images
from modules.pseudo_coloring import apply_pseudo_coloring, get_available_colormaps
from modules.auto_enhancement import (
    auto_enhancement, get_enhancement_methods, get_enhancement_descriptions,
    apply_clahe, apply_gamma_correction, apply_brightness_contrast, 
    apply_unsharp_mask, apply_bilateral_filter
)

# ---------- CONFIG ----------
st.set_page_config(page_title="Image Processing Suite", layout="wide")
st.title("🌀 Image Processing Suite — Advanced Mode")
st.markdown("Transformasi citra lengkap: Auto Straighten, Enhancement, Morphing, dan Pseudo Coloring")

# ========== HELPER FUNCTIONS (Deklarasi Tunggal) ==========
def read_image(file):
    """Baca gambar dari file upload"""
    image = Image.open(file).convert("RGB")
    return np.array(image)[:, :, ::-1]


def to_pil(bgr):
    """Konversi BGR ke PIL Image"""
    return Image.fromarray(cv2.cvtColor(bgr, cv2.COLOR_BGR2RGB))


def rotate_and_scale(img, angle, scale, interp, keep_size):
    """Rotasi dan scale gambar"""
    h, w = img.shape[:2]
    center = (w // 2, h // 2)
    M = cv2.getRotationMatrix2D(center, angle, scale)
    if keep_size:
        dst = cv2.warpAffine(img, M, (w, h), flags=interp, borderMode=cv2.BORDER_REFLECT)
    else:
        abs_cos = abs(M[0, 0])
        abs_sin = abs(M[0, 1])
        new_w = int(h * abs_sin + w * abs_cos)
        new_h = int(h * abs_cos + w * abs_sin)
        M[0, 2] += (new_w / 2) - center[0]
        M[1, 2] += (new_h / 2) - center[1]
        dst = cv2.warpAffine(img, M, (new_w, new_h), flags=interp, borderMode=cv2.BORDER_REFLECT)
    return dst


def show_histogram(image_rgb, title="Histogram RGB"):
    """Tampilkan histogram RGB"""
    fig, ax = plt.subplots(figsize=(5, 2.5))
    for i, col in enumerate(("r", "g", "b")):
        histogram = cv2.calcHist([image_rgb], [i], None, [256], [0, 256])
        ax.plot(histogram, color=col, linewidth=2)
    ax.set_xlim(0, 256)
    max_val = int(max([cv2.calcHist([image_rgb], [i], None, [256], [0, 256]).max() for i in range(3)]))
    ax.set_ylim(0, max_val)
    ax.set_title(title, fontsize=10, fontweight='bold')
    ax.grid(alpha=0.3)
    st.pyplot(fig, use_container_width=True)


def show_image_stats(image_bgr, title="Statistik Gambar"):
    """Tampilkan statistik gambar"""
    image_rgb = cv2.cvtColor(image_bgr, cv2.COLOR_BGR2RGB)
    h, w = image_bgr.shape[:2]
    
    st.markdown(f"#### {title}")
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Resolusi", f"{w}×{h} px")
    with col2:
        st.metric("Ukuran File", f"{image_bgr.nbytes / (1024*1024):.2f} MB")
    with col3:
        mean_brightness = np.mean(cv2.cvtColor(image_bgr, cv2.COLOR_BGR2GRAY))
        st.metric("Brightness Rata-rata", f"{mean_brightness:.1f}")


def apply_enhancement_method(image, method, **kwargs):
    """Apply enhancement method dengan parameter custom"""
    if method == "None":
        return image
    elif method == "CLAHE (Adaptive)":
        return apply_clahe(image, clip_limit=kwargs.get('clahe_clip', 2.0), 
                         tile_size=kwargs.get('clahe_tile', 8))
    elif method == "Gamma Correction":
        return apply_gamma_correction(image, gamma=kwargs.get('gamma_val', 1.0))
    elif method == "Bilateral Filter":
        return apply_bilateral_filter(image, diameter=kwargs.get('bilateral_d', 9),
                                    sigma_color=kwargs.get('bilateral_color', 75))
    elif method == "Unsharp Mask":
        return apply_unsharp_mask(image, sigma=kwargs.get('unsharp_sigma', 1.0),
                               strength=kwargs.get('unsharp_strength', 1.0))
    elif method == "Histogram Equalization":
        return auto_enhancement(image, method='histogram')
    return image


# ---------- INTERPOLATION MAPPING ----------
interp_map = {
    "Nearest": cv2.INTER_NEAREST,
    "Linear": cv2.INTER_LINEAR,
    "Cubic": cv2.INTER_CUBIC,
    "Lanczos4": cv2.INTER_LANCZOS4,
}


# ---------- SESSION STATE ----------
if 'current_image' not in st.session_state:
    st.session_state.current_image = None
if 'original_image' not in st.session_state:
    st.session_state.original_image = None
if 'all_uploaded_files' not in st.session_state:
    st.session_state.all_uploaded_files = None
if 'processed_images' not in st.session_state:
    st.session_state.processed_images = {}

# ---------- SIDEBAR ----------
with st.sidebar:
    st.header("⚙️ Pengaturan Transformasi")
    
    # File Upload - Multiple Files
    uploaded_files = st.file_uploader(
        "📁 Upload gambar (PNG/JPG) - Bisa multiple files", 
        type=["png", "jpg", "jpeg"],
        accept_multiple_files=True
    )
    
    if uploaded_files:
        # Jika ada multiple files, buat selectbox untuk memilih
        if len(uploaded_files) > 1:
            st.info(f"📊 Total gambar yang di-upload: {len(uploaded_files)}")
            selected_image_idx = st.selectbox(
                "Pilih gambar untuk diproses",
                range(len(uploaded_files)),
                format_func=lambda x: f"Gambar {x+1}: {uploaded_files[x].name}"
            )
            uploaded_file = uploaded_files[selected_image_idx]
        else:
            uploaded_file = uploaded_files[0]
        
        if uploaded_file is not None:
            st.session_state.original_image = read_image(uploaded_file)
            st.session_state.current_image = st.session_state.original_image.copy()
            st.session_state.all_uploaded_files = uploaded_files
    else:
        st.session_state.all_uploaded_files = None

    st.markdown("---")
    st.subheader("🔧 Pilihan Transformasi")
    
    # Tabs untuk berbagai transformasi
    tab1, tab2, tab3, tab4 = st.tabs(
        ["Auto Straighten", "Enhancement", "Rotation & Scale", "Coloring"]
    )
    
    # TAB 1: AUTO STRAIGHTEN
    with tab1:
        st.markdown("#### 🔄 Auto Straighten Settings")
        auto_fix = st.checkbox("Aktifkan Auto Straighten (Hough Transform)", value=False, key="auto_fix")
        if auto_fix:
            st.info("Auto straighten akan mendeteksi dan meluruskan kemiringan gambar secara otomatis")
    
    # TAB 2: ENHANCEMENT
    with tab2:
        st.markdown("#### ✨ Image Enhancement")
        enhancement_methods = get_enhancement_methods()
        selected_enhancement = st.selectbox("Pilih metode enhancement", enhancement_methods)
        
        enhancement_desc = get_enhancement_descriptions()
        if selected_enhancement != "None":
            st.caption(f"💡 {enhancement_desc[selected_enhancement]}")
        
        # Advanced Enhancement Options
        if selected_enhancement == "CLAHE (Adaptive)":
            clahe_clip = st.slider("CLAHE Clip Limit", 1.0, 5.0, 2.0, step=0.5)
            clahe_tile = st.slider("CLAHE Tile Size", 4, 16, 8, step=1)
        elif selected_enhancement == "Gamma Correction":
            gamma_val = st.slider("Gamma Value", 0.5, 2.5, 1.0, step=0.1)
        elif selected_enhancement == "Bilateral Filter":
            bilateral_d = st.slider("Diameter", 5, 15, 9, step=2)
            bilateral_color = st.slider("Sigma Color", 25, 150, 75, step=25)
        elif selected_enhancement == "Unsharp Mask":
            unsharp_sigma = st.slider("Sigma", 0.5, 3.0, 1.0, step=0.5)
            unsharp_strength = st.slider("Strength", 0.5, 3.0, 1.0, step=0.5)
        elif selected_enhancement == "Histogram Equalization":
            st.info("Histogram Equalization menggunakan pengaturan otomatis optimal")
    
    # TAB 3: ROTATION & SCALE
    with tab3:
        st.markdown("#### 🌀 Rotation & Scaling")
        angle = st.slider("Rotation angle (°)", -180.0, 180.0, 0.0, step=1.0)
        scale = st.slider("Scale (zoom)", 0.1, 3.0, 1.0, step=0.05)
        interp_option = st.selectbox("Interpolation", ["Linear", "Nearest", "Cubic", "Lanczos4"])
        keep_size = st.checkbox("Pertahankan ukuran kanvas", value=True)
    
    # TAB 4: COLORING
    with tab4:
        st.markdown("#### 🎨 Pseudo Coloring")
        colormap = st.selectbox("Pilih colormap", ["None"] + get_available_colormaps())
        if colormap != "None":
            st.caption(f"✨ Colormap: {colormap}")
    
    st.markdown("---")
    
    # Additional Options
    show_hist = st.checkbox("📊 Tampilkan Histogram", value=True)
    show_comparison = st.checkbox("🔀 Perbandingan Before-After", value=True)
    
    st.markdown("---")
    save_btn = st.button("💾 Simpan hasil (PNG)", type="primary")
    
    # BATCH PROCESSING OPTIONS
    if st.session_state.all_uploaded_files and len(st.session_state.all_uploaded_files) > 1:
        st.markdown("---")
        st.subheader("🔄 Batch Processing")
        batch_process = st.checkbox("Terapkan ke semua gambar", value=False)
        if batch_process:
            st.info("✨ Transformasi akan diterapkan ke semua gambar yang di-upload")
            save_all_btn = st.button("💾 Simpan semua hasil (ZIP)", type="secondary")
        else:
            save_all_btn = False


# ---------- MAIN APPLICATION ----------
if st.session_state.original_image is not None:
    src = st.session_state.original_image
    h, w = src.shape[:2]
    interp_flag = interp_map.get(interp_option, cv2.INTER_LINEAR)
    
    # Prepare transformation parameters
    enhancement_params = {}
    if selected_enhancement == "CLAHE (Adaptive)":
        enhancement_params = {'clahe_clip': clahe_clip, 'clahe_tile': clahe_tile}
    elif selected_enhancement == "Gamma Correction":
        enhancement_params = {'gamma_val': gamma_val}
    elif selected_enhancement == "Bilateral Filter":
        enhancement_params = {'bilateral_d': bilateral_d, 'bilateral_color': bilateral_color}
    elif selected_enhancement == "Unsharp Mask":
        enhancement_params = {'unsharp_sigma': unsharp_sigma, 'unsharp_strength': unsharp_strength}
    
    # FUNCTION TO APPLY TRANSFORMATIONS
    def apply_all_transformations(img, auto_fix_enabled, enhancement_method, enhancement_pars, rot_angle, rot_scale, interp_flag_val, keep_size_val, color_map):
        """Apply all transformations to image"""
        result_img = img.copy()
        
        # STEP 1: AUTO STRAIGHTEN
        if auto_fix_enabled:
            result_img, _ = auto_straighten(result_img)
        
        # STEP 2: ENHANCEMENT
        if enhancement_method != "None":
            result_img = apply_enhancement_method(result_img, enhancement_method, **enhancement_pars)
        
        # STEP 3: ROTATION & SCALING
        if rot_angle != 0.0 or rot_scale != 1.0:
            result_img = rotate_and_scale(result_img, rot_angle, rot_scale, interp_flag_val, keep_size_val)
        
        # STEP 4: PSEUDO COLORING
        if color_map != "None":
            result_img = apply_pseudo_coloring(result_img, color_map)
        
        return result_img
    
    # PROCESS SINGLE OR BATCH
    if 'batch_process' in locals() and batch_process and st.session_state.all_uploaded_files:
        # BATCH PROCESSING MODE
        st.markdown("---")
        st.header("🔄 Batch Processing - Semua Gambar")
        
        progress_bar = st.progress(0)
        status_text = st.empty()
        
        all_results = {}
        for idx, file in enumerate(st.session_state.all_uploaded_files):
            status_text.text(f"Processing: {file.name} ({idx+1}/{len(st.session_state.all_uploaded_files)})")
            
            img = read_image(file)
            processed = apply_all_transformations(
                img, auto_fix, selected_enhancement, enhancement_params, 
                angle, scale, interp_flag, keep_size, colormap
            )
            all_results[file.name] = processed
            progress_bar.progress((idx + 1) / len(st.session_state.all_uploaded_files))
        
        status_text.success(f"✅ Semua {len(all_results)} gambar selesai diproses!")
        
        # Display batch results in gallery
        st.subheader("📸 Gallery Hasil Batch Processing")
        cols = st.columns(min(3, len(all_results)))
        for idx, (filename, processed_img) in enumerate(all_results.items()):
            with cols[idx % len(cols)]:
                st.image(to_pil(processed_img), caption=filename, use_container_width=True)
        
        # Save all as ZIP
        if 'save_all_btn' in locals() and save_all_btn:
            import zipfile
            import tempfile
            
            with tempfile.NamedTemporaryFile(delete=False, suffix='.zip') as tmp_zip:
                with zipfile.ZipFile(tmp_zip.name, 'w') as zf:
                    for filename, processed_img in all_results.items():
                        buffer = io.BytesIO()
                        to_pil(processed_img).save(buffer, format="PNG")
                        name_without_ext = filename.rsplit('.', 1)[0]
                        zf.writestr(f"{name_without_ext}_processed.png", buffer.getvalue())
                
                with open(tmp_zip.name, 'rb') as f:
                    st.download_button(
                        "⬇️ Download Semua Hasil (ZIP)",
                        data=f,
                        file_name="batch_processing_results.zip",
                        mime="application/zip",
                        type="primary"
                    )
                st.success("✅ Semua gambar siap diunduh dalam format ZIP!")
    
    else:
        # SINGLE IMAGE PROCESSING MODE
        # STEP 1: AUTO STRAIGHTEN
        if auto_fix:
            result, detected_angle = auto_straighten(src)
            st.success(f"✅ Auto Straighten berhasil. Sudut koreksi: {detected_angle:.2f}°")
        else:
            result = src.copy()
        
        # STEP 2: ENHANCEMENT
        if selected_enhancement != "None":
            result = apply_enhancement_method(result, selected_enhancement, **enhancement_params)
        
        # STEP 3: ROTATION & SCALING (only if manual angle/scale != 0/1)
        if angle != 0.0 or scale != 1.0:
            result = rotate_and_scale(result, angle, scale, interp_flag, keep_size)
        
        # STEP 4: PSEUDO COLORING
        if colormap != "None":
            result = apply_pseudo_coloring(result, colormap)
    
    # ---------- DISPLAY RESULTS ----------
    st.markdown("---")
    st.header("📊 Hasil Transformasi")
    
    # Display Original & Result Side by Side
    if show_comparison:
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("🖼️ Gambar Asli (Original)")
            st.image(to_pil(src), use_container_width=True)
            show_image_stats(src, "Statistik Gambar Asli")
            if show_hist:
                show_histogram(cv2.cvtColor(src, cv2.COLOR_BGR2RGB), "Histogram Asli")
        
        with col2:
            st.subheader("🎨 Hasil Transformasi (Result)")
            st.image(to_pil(result), use_container_width=True)
            show_image_stats(result, "Statistik Hasil Transformasi")
            if show_hist:
                show_histogram(cv2.cvtColor(result, cv2.COLOR_BGR2RGB), "Histogram Hasil")
    else:
        st.subheader("🎨 Hasil Transformasi")
        st.image(to_pil(result), use_container_width=True)
        show_image_stats(result, "Statistik Hasil Transformasi")
    
    # ---------- MORPHING ANIMATION ----------
    st.markdown("---")
    st.header("✨ Morphing Animation (Before → After)")
    st.markdown("Geser slider untuk melihat transisi halus dari gambar asli ke hasil transformasi")
    alpha = st.slider("Transition progress", 0.0, 1.0, 0.0, step=0.05, label_visibility="collapsed")
    morphed = morph_images(src, result, alpha)
    st.image(to_pil(morphed), caption=f"Transisi dengan α = {alpha:.2f}", use_container_width=True)
    
    # ---------- DETAILED METADATA ----------
    st.markdown("---")
    st.header("📋 Metadata & Informasi Transformasi")
    
    metadata_col1, metadata_col2, metadata_col3 = st.columns(3)
    
    with metadata_col1:
        st.markdown("**Informasi Gambar**")
        st.write({
            "Resolusi Asli": f"{w}×{h} px",
            "Resolusi Hasil": f"{result.shape[1]}×{result.shape[0]} px",
            "Tipe Format": "BGR"
        })
    
    with metadata_col2:
        st.markdown("**Parameter Transformasi**")
        st.write({
            "Auto Straighten": "✅ Aktif" if auto_fix else "❌ Nonaktif",
            "Enhancement": selected_enhancement,
            "Interpolation": interp_option,
            "Rotation": f"{angle}°",
            "Scale": f"{scale}x"
        })
    
    with metadata_col3:
        st.markdown("**Efek Tambahan**")
        st.write({
            "Pseudo Coloring": colormap if colormap != "None" else "❌ Nonaktif",
            "Morphing Alpha": f"{alpha:.2f}",
            "Show Histogram": "✅ Ya" if show_hist else "❌ Tidak"
        })
    
    # ---------- PROCESSING LOG ----------
    st.markdown("---")
    st.subheader("📝 Log Pemrosesan")
    processing_steps = []
    processing_steps.append("✓ Gambar berhasil dimuat")
    if auto_fix:
        processing_steps.append(f"✓ Auto straighten diterapkan ({detected_angle:.2f}°)")
    if selected_enhancement != "None":
        processing_steps.append(f"✓ Enhancement: {selected_enhancement}")
    if angle != 0.0 or scale != 1.0:
        processing_steps.append(f"✓ Rotasi & Scale diterapkan")
    if colormap != "None":
        processing_steps.append(f"✓ Pseudo coloring: {colormap}")
    
    for step in processing_steps:
        st.caption(step)
    
    # ---------- SAVE FUNCTIONALITY ----------
    st.markdown("---")
    if save_btn:
        buffer = io.BytesIO()
        to_pil(result).save(buffer, format="PNG")
        st.download_button(
            "⬇️ Download Hasil Transformasi (PNG)",
            data=buffer.getvalue(),
            file_name="image_processing_result.png",
            mime="image/png",
            type="primary"
        )
        st.balloons()
        st.success("✅ Gambar siap diunduh!")
    
else:
    st.info("📁 Upload gambar terlebih dahulu untuk memulai pemrosesan")
    st.markdown("""
    ### 🚀 Panduan Penggunaan:
    1. **Upload Gambar**: Klik 'Upload gambar' di sidebar
    2. **Pilih Transformasi**: Gunakan tab-tab di sidebar untuk memilih transformasi
    3. **Preview Hasil**: Lihat hasil real-time di layar utama
    4. **Simpan**: Klik tombol 'Simpan hasil (PNG)' untuk mengunduh
    
    ### ✨ Fitur Tersedia:
    - 🔄 **Auto Straighten**: Koreksi kemiringan otomatis
    - ✨ **Enhancement**: 5 metode peningkatan kualitas gambar
    - 🌀 **Rotation & Scale**: Rotasi dan pembesaran gambar
    - 🎨 **Pseudo Coloring**: 12 palet warna berbeda
    - ✨ **Morphing**: Transisi halus antara gambar
    - 📊 **Histogram**: Analisis distribusi warna
    """)
