from flask import Flask, render_template, request, make_response
import time

app = Flask(__name__)

# --- ALGORITMA KMP (Knuth-Morris-Pratt) ---
def compute_lps(pattern):
    lps = [0] * len(pattern)
    length, i = 0, 1
    while i < len(pattern):
        if pattern[i] == pattern[length]:
            length += 1
            lps[i] = length
            i += 1
        else:
            if length != 0:
                length = lps[length-1]
            else:
                lps[i] = 0
                i += 1
    return lps

def kmp_search(text, pattern):
    if not pattern: return False
    n, m = len(text), len(pattern)
    lps = compute_lps(pattern)
    i = j = 0
    while i < n:
        if pattern[j].lower() == text[i].lower():
            i += 1
            j += 1
        if j == m:
            return True
        elif i < n and pattern[j].lower() != text[i].lower():
            if j != 0:
                j = lps[j-1]
            else:
                i += 1
    return False

# --- DATABASE 50 DATA SKRIPSI ---
database_skripsi = [
    {"id": 1, "judul": "Analisis Perbandingan Algoritma KMP dan Jaro-Winkler pada Nama Mahasiswa", "matkul": "Algoritma Pemrograman", "penulis": "Budi Santoso", "deskripsi": "Studi efisiensi exact vs approximate matching."},
    {"id": 2, "judul": "Implementasi KMP untuk Pencarian Judul Skripsi Berbasis Web", "matkul": "Struktur Data", "penulis": "Ahmad Fauzi", "deskripsi": "Optimasi pencarian string pada database repositori digital."},
    {"id": 3, "judul": "Evaluasi Algoritma Hamming Distance untuk Deteksi Kemiripan Teks", "matkul": "Keamanan Data", "penulis": "Citra Lestari", "deskripsi": "Pengukuran jarak antar karakter pada string pendek."},
    {"id": 4, "judul": "Integrasi TF-IDF dan KMP untuk Peningkatan Relevansi Pencarian", "matkul": "Information Retrieval", "penulis": "Dian Pratama", "deskripsi": "Pembobotan kata kunci pada sistem temu kembali informasi."},
    {"id": 5, "judul": "Pengaruh Preprocessing Case Folding terhadap Akurasi Algoritma Matching", "matkul": "Sains Data", "penulis": "Eko Wahyudi", "deskripsi": "Analisis dampak normalisasi teks pada pencarian entitas."},
    {"id": 6, "judul": "Analisis Efisiensi Dense Text Retrieval pada Dokumen Skripsi", "matkul": "Artificial Intelligence", "penulis": "Fanny Amalia", "deskripsi": "Studi perbandingan retrieval berbasis vektor dan keyword."},
    {"id": 7, "judul": "Implementasi Semantic Matching untuk Pengelompokan Topik Riset", "matkul": "Natural Language Processing", "penulis": "Gilang Ramadhan", "deskripsi": "Pencocokan makna teks menggunakan embedding."},
    {"id": 8, "judul": "Transformasi Digital Repositori Kampus Menggunakan Framework Flask", "matkul": "Pemrograman Web", "penulis": "Hesti Putri", "deskripsi": "Meningkatkan produktivitas akses dokumen digital."},
    {"id": 9, "judul": "Rancang Bangun Sistem Informasi Arsip Skripsi Berbasis Cloud", "matkul": "Sistem Informasi", "penulis": "Indra Wijaya", "deskripsi": "Ketersediaan data dalam ekosistem pendidikan modern."},
    {"id": 10, "judul": "Sistem Temu Kembali Dokumen PDF Menggunakan Algoritma Pattern Matching", "matkul": "Sistem Basis Data", "penulis": "Joko Susilo", "deskripsi": "Ekstraksi informasi otomatis dari file digital."},
    {"id": 11, "judul": "Penerapan Strategi Divide and Conquer pada Pencarian String Skala Besar", "matkul": "Analisis Algoritma", "penulis": "Kurnia Sari", "deskripsi": "Optimalisasi waktu eksekusi pada dataset masif."},
    {"id": 12, "judul": "Klasifikasi Sentimen Opini Publik Menggunakan Naive Bayes", "matkul": "Data Science", "penulis": "Lutfi Hakim", "deskripsi": "Analisis teks media sosial untuk pemetaan persepsi."},
    {"id": 13, "judul": "Analisis Keamanan Jaringan Wireless terhadap Serangan DDoS", "matkul": "Keamanan Jaringan", "penulis": "Maya Indah", "deskripsi": "Uji penetrasi protokol WPA2 pada infrastruktur TI."},
    {"id": 14, "judul": "Pengembangan Game Edukasi Matematika Berbasis Unity", "matkul": "Multimedia", "penulis": "Nanda Kurniawan", "deskripsi": "Interaksi visual untuk pembelajaran anak usia dini."},
    {"id": 15, "judul": "Implementasi IoT untuk Monitoring Kelembaban Tanah Otomatis", "matkul": "Sistem Tertanam", "penulis": "Oky Saputra", "deskripsi": "Kendali penyiraman otomatis berbasis sensor kelembaban."},
    {"id": 16, "judul": "Analisis Efisiensi Memori pada Algoritma Pattern Matching", "matkul": "Analisis Algoritma", "penulis": "Putra Pratama", "deskripsi": "Studi penggunaan ram pada pemrosesan string besar."},
    {"id": 17, "judul": "Evaluasi Performa Pencarian Teks pada Database NoSQL", "matkul": "Sistem Basis Data", "penulis": "Qori Aina", "deskripsi": "Perbandingan kecepatan query pada MongoDB dan MySQL."},
    {"id": 18, "judul": "Implementasi Metode Vector Space Model untuk Temu Kembali Informasi", "matkul": "Information Retrieval", "penulis": "Rian Hidayat", "deskripsi": "Perhitungan bobot dokumen menggunakan cosine similarity."},
    {"id": 19, "judul": "Optimasi Pencarian String Menggunakan Struktur Data Suffix Tree", "matkul": "Struktur Data", "penulis": "Siska Putri", "deskripsi": "Meningkatkan kecepatan pencarian pola pada teks panjang."},
    {"id": 20, "judul": "Audit Sistem Informasi Akademik Menggunakan Framework COBIT 2019", "matkul": "Tata Kelola TI", "penulis": "Taufik Ismail", "deskripsi": "Evaluasi kepatuhan dan tata kelola TI universitas."},
    {"id": 21, "judul": "Penerapan Algoritma Boyer-Moore pada Sistem Deteksi Intrusi", "matkul": "Keamanan Jaringan", "penulis": "Ulfa Maria", "deskripsi": "Pencocokan pola serangan pada paket data jaringan."},
    {"id": 22, "judul": "Rancang Bangun API Gateway untuk Arsitektur Microservices", "matkul": "Pemrograman Backend", "penulis": "Vina Amalia", "deskripsi": "Manajemen routing dan autentikasi pada layanan web."},
    {"id": 23, "judul": "Analisis Kompleksitas Waktu Algoritma Pencarian String", "matkul": "Teori Komputasi", "penulis": "Wawan Setiawan", "deskripsi": "Perbandingan notasi Big-O pada KMP dan Naive."},
    {"id": 24, "judul": "Sistem Identifikasi Plagiarisme Menggunakan Algoritma Winnowing", "matkul": "Natural Language Processing", "penulis": "Xander Cahya", "deskripsi": "Deteksi kesamaan dokumen berbasis fingerprinting."},
    {"id": 25, "judul": "Pengembangan Dashboard Monitoring Jaringan Berbasis Real-time", "matkul": "Administrasi Jaringan", "penulis": "Yuni Shara", "deskripsi": "Visualisasi trafik menggunakan protokol SNMP."},
    {"id": 26, "judul": "Implementasi K-Means Clustering untuk Segmentasi Judul Skripsi", "matkul": "Data Mining", "penulis": "Zaki Anwar", "deskripsi": "Pengelompokan otomatis topik riset mahasiswa."},
    {"id": 27, "judul": "Sistem Informasi Geografis Pemetaan Sebaran Alumni Informatika", "matkul": "Sistem Informasi", "penulis": "Anisa Rahma", "deskripsi": "Visualisasi lokasi alumni berbasis web GIS."},
    {"id": 28, "judul": "Analisis Keamanan Protokol HTTPS terhadap Serangan Man-in-the-Middle", "matkul": "Cyber Security", "penulis": "Bagus Adi", "deskripsi": "Pengujian integritas data pada jalur enkripsi SSL."},
    {"id": 29, "judul": "Rancang Bangun Sistem Antrean Cloud Berbasis Micro-framework", "matkul": "Komputasi Awan", "penulis": "Candra Kirana", "deskripsi": "Implementasi serverless function untuk antrean publik."},
    {"id": 30, "judul": "Efektivitas Pencarian Kata Kunci pada Dokumen Hasil Scanning OCR", "matkul": "Pengolahan Citra", "penulis": "Dedi Mulyadi", "deskripsi": "Akurasi algoritma KMP pada teks yang mengandung noise."},
    {"id": 31, "judul": "Pengembangan Sistem Manajemen Konten Digital Berbasis Flask", "matkul": "Pemrograman Web", "penulis": "Endang S.", "deskripsi": "Pengelolaan aset media secara dinamis dan efisien."},
    {"id": 32, "judul": "Optimasi Indeks Pencarian pada Metadata Repositori Institusi", "matkul": "Sistem Basis Data", "penulis": "Feri Irawan", "deskripsi": "Penggunaan B-Tree untuk mempercepat pencarian judul."},
    {"id": 33, "judul": "Sistem Pendukung Keputusan Penentuan Dosen Pembimbing Skripsi", "matkul": "Sistem Informasi", "penulis": "Gita Gutawa", "deskripsi": "Menggunakan metode Profile Matching."},
    {"id": 34, "judul": "Analisis Performa Web Server Nginx dalam Menangani Request Masif", "matkul": "Infrastruktur Jaringan", "penulis": "Heri Purnomo", "deskripsi": "Uji beban dan konkurensi pada lingkungan cloud."},
    {"id": 35, "judul": "Rancang Bangun Aplikasi Mobile Library Tracker Berbasis Android", "matkul": "Pemrograman Mobile", "penulis": "Ika Bella", "deskripsi": "Pelacakan lokasi buku menggunakan barcode scanner."},
    {"id": 36, "judul": "Implementasi Algoritma Floyd-Warshall untuk Rute Terpendek Logistik", "matkul": "Logika Matematika", "penulis": "Joni Iskandar", "deskripsi": "Optimasi biaya pengiriman barang antar cabang."},
    {"id": 37, "judul": "Pengembangan Portal Riset Mahasiswa Berbasis Open Access", "matkul": "Sistem Informasi Bisnis", "penulis": "Kiki Amalia", "deskripsi": "Meningkatkan sitasi melalui keterbukaan data."},
    {"id": 38, "judul": "Analisis Keamanan JSON Web Token (JWT) pada Autentikasi API", "matkul": "Pemrograman Jaringan", "penulis": "Luki Perdana", "deskripsi": "Pengujian kerentanan token pada aplikasi web."},
    {"id": 39, "judul": "Sistem Deteksi Kemiripan Source Code Menggunakan Algoritma Greedy", "matkul": "Rekayasa Perangkat Lunak", "penulis": "Momonon", "deskripsi": "Pencegahan plagiarisme tugas pemrograman mahasiswa."},
    {"id": 40, "judul": "Klasifikasi Dokumen Berita Menggunakan Multinomial Naive Bayes", "matkul": "Machine Learning", "penulis": "Nina Zatulini", "deskripsi": "Kategorisasi otomatis artikel berita ke dalam topik terkait."},
    {"id": 41, "judul": "Analisis Efektivitas Virtual Private Network pada Keamanan Data", "matkul": "Keamanan Jaringan", "penulis": "Opan Safari", "deskripsi": "Perbandingan performa protokol OpenVPN dan WireGuard."},
    {"id": 42, "judul": "Rancang Bangun Virtual Tour Perpustakaan Berbasis Web VR", "matkul": "Multimedia", "penulis": "Panji Petualang", "deskripsi": "Simulasi kunjungan fisik secara digital 360 derajat."},
    {"id": 43, "judul": "Implementasi Enkripsi End-to-End pada Sistem Pesan Instan", "matkul": "Kriptografi", "penulis": "Qonita Syahab", "deskripsi": "Penggunaan algoritma Diffie-Hellman untuk pertukaran kunci."},
    {"id": 44, "judul": "Sistem Informasi Manajemen Tugas Akhir Berbasis Alur Kerja", "matkul": "Manajemen Proyek TI", "penulis": "Rendy Pangalila", "deskripsi": "Monitoring progress bimbingan secara sistematis."},
    {"id": 45, "judul": "Analisis Sentimen Film Menggunakan Algoritma Random Forest", "matkul": "Machine Learning", "penulis": "Sule Sutisna", "deskripsi": "Klasifikasi rating berdasarkan ulasan penonton."},
    {"id": 46, "judul": "Pengembangan Aplikasi Monitoring Diet dan Kalori", "matkul": "Sains Data", "penulis": "Tina Toon", "deskripsi": "Menghitung asupan gizi harian pengguna."},
    {"id": 47, "judul": "Implementasi IDS (Intrusion Detection System) Suricata", "matkul": "Keamanan Jaringan", "penulis": "Uus Komedian", "deskripsi": "Monitoring trafik mencurigakan secara real-time."},
    {"id": 48, "judul": "Rancang Bangun Platform Crowdfunding Pendidikan Berbasis Web", "matkul": "Etika Profesi IT", "penulis": "Vicky Prasetyo", "deskripsi": "Fasilitasi bantuan dana pendidikan secara transparan."},
    {"id": 49, "judul": "Analisis Kompresi Data Menggunakan Algoritma Lempel-Ziv-Welch", "matkul": "Sains Komputer", "penulis": "Wendy Cagur", "deskripsi": "Efisiensi penyimpanan file pada sistem arsip."},
    {"id": 50, "judul": "Pengembangan Sistem Prediksi Kelulusan Mahasiswa Tepat Waktu", "matkul": "Analisis Data", "penulis": "Zaskia Gothic", "deskripsi": "Menggunakan metode Decision Tree C4.5."},
]

@app.route('/', methods=['GET', 'POST'])
def index():
    query = ""
    results = []
    exec_time = 0
    if request.method == 'POST':
        query = request.form.get('keyword')
        if query:
            start_time = time.time()
            # Mencari di judul atau mata kuliah menggunakan KMP
            results = [j for j in database_skripsi if kmp_search(j['judul'], query) or kmp_search(j['matkul'], query)]
            exec_time = (time.time() - start_time) * 1000 
    return render_template('index.html', results=results, query=query, time=round(exec_time, 4))

@app.route('/download/<int:skripsi_id>')
def download_file(skripsi_id):
    # Mengambil data dari database berdasarkan ID
    data = next((item for item in database_skripsi if item["id"] == skripsi_id), None)
    if data:
        # Membuat isi teks untuk didownload
        content = f"ID SKRIPSI: {data['id']}\n"
        content += f"JUDUL: {data['judul']}\n"
        content += f"MATKUL: {data['matkul']}\n"
        content += f"PENULIS: {data['penulis']}\n"
        content += f"DESKRIPSI: {data['deskripsi']}\n"
        
        # Membuat response download file teks
        response = make_response(content)
        response.headers['Content-Type'] = 'text/plain'
        response.headers['Content-Disposition'] = f'attachment; filename=Skripsi_{skripsi_id}.txt'
        return response
    return "Data tidak ditemukan", 404

if __name__ == '__main__':
    app.run(debug=True)