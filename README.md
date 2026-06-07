# 🎟️ Concert Ticketing API: Load Balancing Simulation

Repositori ini berisi infrastruktur simulasi dan analisis perbandingan algoritma **Round Robin** dan **Least Connection** menggunakan **NGINX** dan **Docker**. Sistem ini dirancang untuk mendemonstrasikan penanganan *traffic spike* pada kasus sistem pemesanan tiket konser daring (*war tiket*).

> 📄 Dokumen Laporan Akademik Lengkap tersedia di file: [`LAPORAN UJI SIMULASI.pdf`](./LAPORAN%20UJI%20SIMULASI.pdf).

---

## 🏗️ Topologi Arsitektur

Proyek ini mengimplementasikan pola arsitektur *three-tier simulation*:

1. **Load Balancer (Gerbang Proksi)**
   NGINX difungsikan sebagai perute trafik HTTP berskala korporat dan penyedia antarmuka statis pada port `8080`.

2. **Backend Nodes (Pusat Komputasi)**
   3 instansi aplikasi Node.js (Express) independen yang menyimulasikan latensi asinkron *payment gateway* (100ms–1000ms) pada port `3000`.

3. **Client Layer**
   - **Visualizer:** Web statis (Vanilla JS Fetch API) untuk demonstrasi *single request* interaktif.
   - **Stress Tester:** Skrip Python *multithreading* (`concurrent.futures`) untuk menginjeksi 1000 request konkuren secara asinkron.

---

## ⚙️ Persyaratan Sistem

- Docker & Docker Compose
- Python 3.x (dengan pustaka `requests`)

---

## 🚀 Cara Menjalankan Sistem Lokal

### 1. Bangun dan jalankan klaster container

```bash
docker-compose up --build -d
```

### 2. Akses Visualisasi Web

Buka browser dan arahkan ke [http://localhost:8080](http://localhost:8080) untuk melihat antarmuka interaktif.

### 3. Jalankan Pengujian Beban (Stress Testing)

```bash
python test_script.py
```

### 4. Ubah Algoritma ke Least Connection

Buka file `nginx.conf`, hapus tanda `#` pada baris `least_conn;`, lalu jalankan:

```bash
docker-compose restart nginx
```

---

## 📊 Kesimpulan Hasil Pengujian

Parameter pengujian beban: **1000 requests, 50 concurrent users**

### Round Robin

Membagi trafik secara statis dan mutlak rata (~33.3% per node). Pendekatan *blind routing* ini terbukti rentan memicu **Connection Timeout** ketika server dipaksa memproses request baru meskipun sedang menangani transaksi yang lambat.

### Least Connection

Mengalokasikan beban secara dinamis dengan memonitor metrik kesibukan socket TCP aktif. Terbukti lebih superior untuk arsitektur **High Availability** karena proaktif menghindari pengiriman kueri ke node yang sedang mengalami perlambatan (*bottleneck*).

---

## 📝 Catatan

Dikembangkan untuk pemenuhan tugas mata kuliah **Scalable Systems Design**.
