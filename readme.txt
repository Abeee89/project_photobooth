🎥 AI Camera Vision - Computer Vision Web App

Aplikasi web computer vision dengan deteksi kamera real-time dan berbagai efek foto yang menarik.

## ✨ Fitur Utama

### 🎬 Deteksi Kamera Real-time
- Live streaming dari webcam
- Mirror effect untuk pengalaman yang natural
- Resolusi optimal (640x480)

### 🎨 Efek Foto Beragam
- **Normal**: Tanpa efek
- **Vintage**: Efek sepia klasik dengan border vintage
- **Polaroid**: Border putih dengan efek shadow
- **Neon**: Glow effect dengan border neon cyan
- **Film Strip**: Efek roll film dengan perforasi
- **Sketch**: Efek sketsa pensil

### 🖥️ Web Interface Modern
- Desain responsive dan mobile-friendly
- Real-time preview efek
- UI yang intuitif dan menarik
- Animasi dan transisi yang smooth

## 🛠️ Teknologi yang Digunakan

### Backend
- **Flask**: Web framework Python
- **OpenCV**: Computer vision dan image processing
- **NumPy**: Operasi array dan matematika
- **PIL/Pillow**: Image processing tambahan

### Frontend
- **HTML5**: Structure
- **CSS3**: Styling modern dengan gradients dan animations
- **JavaScript**: Interactive functionality
- **Responsive Design**: Mobile-friendly

## 🚀 Cara Menjalankan

### 1. Persiapan Environment

```bash
# Buat virtual environment (opsional tapi direkomendasikan)
python -m venv venv

# Aktivasi virtual environment
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate
```

### 2. Install Dependencies

```bash
# Install semua package yang diperlukan
pip install -r requirements.txt
```

### 3. Buat Folder Template

```bash
# Buat folder templates
mkdir templates

# Pindahkan file index.html ke folder templates/
# Copy code HTML dari artifact ke templates/index.html
```

### 4. Jalankan Aplikasi

```bash
# Jalankan Flask application
python app.py
```

### 5. Akses Web Interface

Buka browser dan kunjungi:
```
http://127.0.0.1:5000
```

## 🎯 Cara Penggunaan

### 1. Akses Kamera
- Aplikasi akan otomatis mengakses kamera default
- Pastikan kamera tidak digunakan aplikasi lain
- Browser akan meminta izin akses kamera

### 2. Pilih Efek
- Klik tombol efek yang diinginkan
- Efek akan langsung terlihat di live preview
- Indikator menunjukkan efek yang sedang aktif

### 3. Ambil Foto
- Klik tombol "📸 Ambil Foto"
- Foto akan diproses dengan efek yang dipilih
- Tombol download akan aktif setelah foto diambil

### 4. Download Foto
- Klik tombol "💾 Download Foto"
- Foto akan tersimpan dengan nama yang mencakup efek dan timestamp

## 🔧 Konfigurasi

### Pengaturan Kamera
Ubah di `app.py`:
```python
# Resolusi kamera
camera.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
camera.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)

# Index kamera (0 untuk default, 1, 2, dst untuk kamera lain)
camera = cv2.VideoCapture(0)
```

### Port dan Host
```python
# Ubah port atau host jika diperlukan
app.run(debug=True, host='127.0.0.1', port=5000)
```

## 🎨 Customization Efek

### Menambah Efek Baru
1. Tambahkan logika efek di fungsi `apply_border_effect()`
2. Tambahkan tombol efek di HTML
3. Update JavaScript untuk handle efek baru

Contoh efek custom:
```python
elif effect_type == "blur":
    # Gaussian blur effect
    frame = cv2.GaussianBlur(frame, (25, 25), 0)
    
    # Add border
    border_size = 20
    frame = cv2.copyMakeBorder(frame, border_size, border_size, 
                             border_size, border_size, 
                             cv2.BORDER_CONSTANT, value=(100, 100, 100))
```

## 🐛 Troubleshooting

### Kamera Tidak Terdeteksi
```python
# Coba index kamera yang berbeda
camera = cv2.VideoCapture(1)  # atau 2, 3, dst
```

### Error Module Not Found
```bash
# Pastikan semua dependencies terinstall
pip install --upgrade pip
pip install -r requirements.txt
```

### Permission Error (macOS/Linux)
```bash
# Beri permission untuk akses kamera
# Atau jalankan dengan sudo jika diperlukan
```

### Browser Tidak Bisa Akses Kamera
- Pastikan menggunakan HTTPS atau localhost
- Check browser permissions untuk kamera
- Restart browser jika perlu

## 📱 Mobile Support

Aplikasi ini responsive dan mendukung mobile device:
- Layout otomatis adjust untuk layar kecil
- Touch-friendly buttons
- Optimized untuk portrait mode

## 🔒 Security Notes

- Aplikasi hanya berjalan di localhost secara default
- Tidak ada data yang disimpan di server
- Semua processing dilakukan real-time

## 📈 Performance Tips

- Tutup aplikasi lain yang menggunakan kamera
- Gunakan resolusi yang sesuai dengan kebutuhan
- Monitor CPU usage untuk performa optimal
