# 🚀 Panduan Lengkap Setup Feline Classification

## Daftar Isi
1. [Instalasi Dependencies](#instalasi-dependencies)
2. [Struktur Project](#struktur-project)
3. [Persiapan Model](#persiapan-model)
4. [Running Aplikasi](#running-aplikasi)
5. [Customization](#customization)
6. [Troubleshooting](#troubleshooting)

---

## Instalasi Dependencies

### Step 1: Buka Terminal/Command Prompt
- **Windows**: Tekan `Win + R`, ketik `cmd`, tekan Enter
- **macOS/Linux**: Buka Terminal aplikasi

### Step 2: Navigasi ke Folder Project
```bash
cd path/ke/folder/feline-classification
```

### Step 3: Buat Virtual Environment
Virtual environment memisahkan dependencies project ini dari Python global

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

Setelah aktivasi, Anda akan melihat `(venv)` di awal terminal

### Step 4: Install Requirements
```bash
pip install -r requirements.txt
```

Tunggu hingga semua package selesai diinstall. Ini bisa memakan waktu beberapa menit untuk TensorFlow.

---

## Struktur Project

Pastikan folder project Anda terlihat seperti ini:

```
feline-classification/
├── app.py                          # Main Flask application
├── model.h5                        # ⭐ TARUH MODEL ANDA DI SINI
├── requirements.txt                # Dependencies
├── README.md                       # Dokumentasi
├── SETUP_GUIDE.md                  # File ini
├── .env.example                    # Contoh environment variables
├── uploads/                        # Folder untuk temporary uploads
│   └── (auto-created)
└── templates/
    └── index.html                  # Frontend HTML
```

### ⭐ Penting: Model Placement
Letakkan file `model.h5` Anda langsung di root folder (sejajar dengan `app.py`)

---

## Persiapan Model

### Memastikan Model Kompatibel

Model Anda harus memenuhi kriteria berikut:

#### 1. Format File
- ✅ Harus `.h5` (Keras format)
- ❌ Jangan `.pb`, `.pth`, atau format lain

#### 2. Arsitektur
- Berbasis MobileNetV2 atau custom CNN
- **Harus loadable** dengan `tf.keras.models.load_model()`

#### 3. Input/Output
- **Input**: Image 224x224 RGB
- **Output**: 5 classes (untuk 5 breed kucing)

#### 4. Preprocessing
Model harus mengharapkan input **normalized 0-1** (divisi 255)

### Jika Model Anda Masih di Format Lain

#### Dari `.pt` (PyTorch) ke `.h5`:
```python
import torch
from torchvision import models
import tensorflow as tf

# Load PyTorch model
pytorch_model = torch.load('your_model.pt')

# Konversi ke ONNX
torch.onnx.export(pytorch_model, ...)

# Konversi ONNX ke TensorFlow
# (Gunakan tools seperti onnx2keras)
```

#### Dari `.pb` (SavedModel) ke `.h5`:
```python
import tensorflow as tf

# Load SavedModel
loaded = tf.saved_model.load('path/to/saved_model')

# Convert to Keras model dan save
# Referensi dokumentasi TensorFlow untuk detail
```

---

## Running Aplikasi

### Step 1: Pastikan Virtual Environment Aktif
```bash
# Windows - Cek ada (venv) di awal terminal
venv\Scripts\activate

# macOS/Linux
source venv/bin/activate
```

### Step 2: Jalankan Flask App
```bash
python app.py
```

### Output yang Diharapkan
```
 * Serving Flask app 'app'
 * Debug mode: on
 * Running on http://127.0.0.1:5000
 * Press CTRL+C to quit
```

### Step 3: Buka di Browser
1. Klik link: `http://localhost:5000` atau
2. Ketik di browser: `http://localhost:5000`

Jika tidak auto-open, coba copy-paste link ke browser favorit Anda.

---

## Customization

### Mengubah Breed Kucing

Edit `app.py`, cari bagian `CAT_BREEDS`:

```python
CAT_BREEDS = {
    0: {
        'name': 'Nama Breed Kelas 0',
        'description': 'Deskripsi singkat breed ini',
        'characteristics': ['Ciri 1', 'Ciri 2', 'Ciri 3', 'Ciri 4']
    },
    1: {
        'name': 'Nama Breed Kelas 1',
        'description': 'Deskripsi...',
        'characteristics': ['...', '...', '...', '...']
    },
    # ... dst sampai 4 (total 5 breeds untuk index 0-4)
}
```

### Contoh: Mengubah ke Breed Indonesia

```python
CAT_BREEDS = {
    0: {
        'name': 'Kucing Liar Indonesia',
        'description': 'Kucing lokal yang sehat, adaptif, dan mandiri',
        'characteristics': ['Adaptif', 'Tangguh', 'Aktif', 'Cerdas']
    },
    1: {
        'name': 'Anggora Turki',
        'description': 'Kucing berbulu panjang yang elegan dan penyayang',
        'characteristics': ['Berbulu panjang', 'Elegan', 'Penyayang', 'Vokal']
    },
    2: {
        'name': 'Persia Modern',
        'description': 'Kucing berbulu tebal dengan kepribadian tenang',
        'characteristics': ['Berbulu tebal', 'Tenang', 'Pemalas', 'Nyaman']
    },
    3: {
        'name': 'Siam Tradisional',
        'description': 'Kucing ramping dengan mata biru menawan',
        'characteristics': ['Mata biru', 'Ramping', 'Vokal', 'Cerdas']
    },
    4: {
        'name': 'Bengal',
        'description': 'Kucing dengan pola liar dan energi tinggi',
        'characteristics': ['Pola liar', 'Energik', 'Atletik', 'Sosial']
    }
}
```

### Mengubah Warna Tema

Edit file `templates/index.html`, cari bagian `:root`:

```css
:root {
    --primary: #2d1b4e;        /* Warna utama (ungu tua) */
    --secondary: #d4845c;       /* Warna accent (oranye) */
    --accent: #f5e6d3;          /* Warna latar accent */
    --success: #6b9f76;         /* Warna sukses (hijau) */
    /* ... warna lainnya */
}
```

#### Contoh: Tema Biru
```css
--primary: #0a3d5c;
--secondary: #3d7db8;
--accent: #e8f1f5;
--success: #4a9d6f;
```

---

## Troubleshooting

### ❌ Error: "ModuleNotFoundError: No module named 'tensorflow'"

**Penyebab**: TensorFlow belum terinstall

**Solusi**:
```bash
# Pastikan virtual environment aktif
pip install tensorflow==2.14.0
```

---

### ❌ Error: "No such file or directory: 'model.h5'"

**Penyebab**: File model.h5 tidak ditemukan

**Solusi**:
1. Pastikan file `model.h5` ada di folder root (sejajar dengan `app.py`)
2. Cek nama file - pastikan exact `model.h5` (case-sensitive di Linux/Mac)
3. Jika nama berbeda, edit di `app.py`:
```python
model = load_model('nama_file_anda.h5')  # Ubah 'nama_file_anda.h5'
```

---

### ❌ Error: "Port 5000 is already in use"

**Penyebab**: Ada aplikasi lain menggunakan port 5000

**Solusi**:

#### Option 1: Ganti port di app.py
```python
if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=8000)  # Ubah 8000
```

#### Option 2: Kill proses yang menggunakan port 5000
```bash
# Windows
netstat -ano | findstr :5000
taskkill /PID <PID> /F

# macOS/Linux
lsof -ti:5000 | xargs kill -9
```

---

### ❌ Error: "Unable to load this Keras file"

**Penyebab**: Model format tidak kompatibel

**Solusi**:
1. Verifikasi model dengan:
```python
import tensorflow as tf
model = tf.keras.models.load_model('model.h5')
print(model.summary())
```

2. Jika error tetap ada, re-save model:
```python
# Load model original Anda
model = tf.keras.models.load_model('old_model.h5')
# Re-save dalam format terbaru
model.save('model.h5')
```

---

### ❌ Error: "Input size mismatch"

**Penyebab**: Model mengharapkan input size beda (bukan 224x224)

**Solusi**:
1. Cek input size model:
```python
import tensorflow as tf
model = tf.keras.models.load_model('model.h5')
print(model.input_shape)  # Akan menunjukkan (None, height, width, channels)
```

2. Edit di `app.py` sesuai dengan input size:
```python
def load_and_prepare_image(image_path):
    img = image.load_img(image_path, target_size=(224, 224))  # Ubah ke size yang benar
    # ...
```

3. Juga edit di `templates/index.html`:
```python
# Edit di Flask app.py:
INPUT_IMAGE_SIZE = 224  # Ubah sesuai model Anda
```

---

### ❌ Hasil prediksi semua 0% atau tidak akurat

**Penyebab**: Preprocessing tidak cocok dengan training model

**Solusi**:

#### Cek preprocessing model Anda:
```python
# Sesuaikan dengan preprocessing saat training
# Jika training menggunakan:
# - Normalisasi 0-1 (divisi 255): app.py sudah benar
# - Normalisasi ImageNet: ubah di app.py:

# Edit di load_and_prepare_image:
img_array = img_array / 255.0  # Default
# Atau jika ImageNet:
from tensorflow.keras.applications.mobilenet_v2 import preprocess_input
img_array = preprocess_input(img_array)
```

#### Jika model custom:
```python
# Ganti dengan preprocessing yang sama saat training
# Contoh: jika training mengurangi mean dan bagi std
mean = np.array([0.485, 0.456, 0.406])
std = np.array([0.229, 0.224, 0.225])
img_array = (img_array / 255.0 - mean) / std
```

---

### ❌ Browser tidak bisa buka http://localhost:5000

**Penyebab**: Flask belum jalan atau ada error startup

**Solusi**:
1. Cek output terminal - ada error message apa?
2. Pastikan virtual environment aktif
3. Coba akses http://127.0.0.1:5000 (bukan localhost)
4. Coba port lain: http://localhost:8000

---

### ❌ Uploaded gambar tidak bisa di-classify

**Penyebab**: Format atau ukuran file tidak sesuai

**Solusi**:
1. Gunakan format: PNG, JPG, JPEG, GIF, atau WebP
2. Ukuran file < 10MB
3. Pastikan file benar-benar image (bukan corrupt)
4. Coba gambar yang lebih sederhana terlebih dahulu

---

### ❌ Aplikasi lambat saat inference

**Penyebab**: GPU tidak digunakan atau hardware terbatas

**Solusi**:
1. Jika ada GPU, pastikan TensorFlow mendeteksinya:
```python
import tensorflow as tf
print(tf.config.list_physical_devices('GPU'))
```

2. Optimasi model dengan quantization atau pruning
3. Gunakan model yang lebih kecil

---

### ✅ Sudah Berhasil Setup?

Selamat! Aplikasi Anda sekarang berjalan. Berikutnya:
1. Upload gambar kucing untuk test
2. Verifikan hasil prediksi
3. Customize breed dan warna sesuai kebutuhan
4. Bagikan ke teman! 🐱

---

## Tips & Tricks

### 1. Development vs Production
```bash
# Development (dengan auto-reload dan debug)
python app.py

# Production (gunakan gunicorn)
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

### 2. Sharing via Network
Jika ingin akses dari device lain di jaringan yang sama:
```
http://<your-computer-ip>:5000
```

Cari IP Anda:
```bash
# Windows
ipconfig

# macOS/Linux
ifconfig
```

### 3. Backup Model
Selalu backup model.h5 Anda:
```bash
cp model.h5 model.h5.backup
```

---

Pertanyaan? Cek kembali langkah-langkah di atas atau review error message di terminal.

Good luck! 🚀
