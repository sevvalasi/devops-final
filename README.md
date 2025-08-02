# DevOps Bootcamp Final Projesi

## Proje Amacı
Bu proje, Docker Compose ile birden fazla servisi bir arada koordine ederek çalışan izole bir uygulama ortamı oluşturmayı hedefler. Flask tabanlı bir web uygulaması, PostgreSQL veritabanı, Adminer yönetim arayüzü ve Nginx reverse proxy içermektedir. Ayrıca log arşivleme (cron job) ve compose’un systemd servisi olarak yönetilmesi gibi Linux özellikleri de eklenmiştir.

---

## Klasör Yapısı

devops-final/
├── app/
│ ├── app.py
│ ├── requirements.txt
│ └── logs/
├── nginx/
│ └── default.conf
├── docker-compose.yml
├── myapp.service
├── cron-job.sh
├── log_archive/
├── screenshots/
│ ├── web-page.png
│ ├── adminer-page.png
└── README.md 

---

## Kurulum Adımları

1. **Gerekli Bağımlılıklar**
    - AWS EC2 Ubuntu sunucusu (gerekli portlar: 22, 80, 8080 açık)
    - Docker ve docker-compose kurulu

2. **Proje Dosyalarını Yükle**
    ```bash
    git clone <repo-url> && cd devops-final
    # veya dosyaları doğrudan yükleyin
    ```

3. **Container’ları Başlat**
    ```bash
    docker-compose up -d --build
    ```

4. **Veritabanı Tablosunu Oluştur (ilk kurulumda)**
    - Tarayıcıdan `http://<sunucu-ip>:8080` ile Adminer'a bağlanın:
        - System: PostgreSQL
        - Server: db
        - Username: postgres
        - Password: postgres
        - Database: postgres
    - Şu SQL komutunu çalıştırın:
      ```sql
      CREATE TABLE messages (
          id SERIAL PRIMARY KEY,
          name VARCHAR(100) NOT NULL,
          message TEXT NOT NULL,
          created_at TIMESTAMP NOT NULL
      );
      ```

5. **Web Uygulamasını ve Adminer’ı Test Edin**
    - Web App: `http://<sunucu-ip>`
    - Adminer: `http://<sunucu-ip>:8080`

---

## Ek Özellikler

- **Loglama:**  
  Flask uygulaması loglarını `app/logs/app.log` dosyasına yazar.
- **Log Arşivleme (cron-job):**  
  `cron-job.sh` ile her 2 dakikada bir loglar `log_archive/` klasörüne arşivlenir.
- **Systemd Servisi:**  
  `myapp.service` ile Docker Compose ortamı systemctl komutları ile yönetilebilir:
    ```bash
    sudo systemctl start myapp
    sudo systemctl stop myapp
    sudo systemctl restart myapp
    ```

---

## Kullanılan Servisler

- Flask (Python)
- PostgreSQL
- Adminer
- Nginx (reverse proxy)
- Docker ve Docker Compose

---

## Ekran Görüntüleri

**Web Uygulaması**  
![Web Uygulaması](screenshots/app-page.png)

**Adminer**  
![Adminer](screenshots/adminer-page.png)

---

## Hazırlayan

Şevval ASİ 
2025 | DevOps Bootcamp Final Projesi

---
