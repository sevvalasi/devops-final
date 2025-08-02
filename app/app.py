from flask import Flask, render_template_string, request, redirect
import psycopg2
import datetime
import logging
import os

# Loglama ayarları
os.makedirs("logs", exist_ok=True)
logging.basicConfig(filename="logs/app.log", level=logging.INFO)

app = Flask(__name__)

def get_db_connection():
    conn = psycopg2.connect(
        dbname="postgres",
        user="postgres",
        password="postgres",
        host="db",
        port=5432
    )
    return conn

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        name = request.form["name"]
        message = request.form["message"]
        conn = get_db_connection()
        cur = conn.cursor()
        cur.execute("INSERT INTO messages (name, message, created_at) VALUES (%s, %s, %s);",
                    (name, message, datetime.datetime.now()))
        conn.commit()
        cur.close()
        conn.close()
        logging.info(f"New message: {name} - {message}")
        return redirect("/")
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("SELECT id, name, message, created_at FROM messages ORDER BY created_at DESC;")
    messages = cur.fetchall()
    cur.close()
    conn.close()
    return render_template_string('''
<!DOCTYPE html>
<html lang="tr">
<head>
    <meta charset="UTF-8">
    <title>Mesaj Kutusu</title>
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css" rel="stylesheet">
</head>
<body class="bg-light">
    <div class="container py-5">
        <div class="row justify-content-center">
            <div class="col-md-8">
                <div class="card shadow-sm rounded-4">
                    <div class="card-body">
                        <h2 class="mb-4 text-primary text-center">Mesaj Kutusu</h2>
                        <form method="post" class="mb-4">
                            <div class="mb-3">
                                <label class="form-label">İsim</label>
                                <input name="name" class="form-control rounded-3" required>
                            </div>
                            <div class="mb-3">
                                <label class="form-label">Mesaj</label>
                                <input name="message" class="form-control rounded-3" required>
                            </div>
                            <button type="submit" class="btn btn-primary rounded-pill px-4">Gönder</button>
                        </form>
                        <hr>
                        <h4 class="mt-4 mb-3 text-secondary">Kayıtlı Mesajlar</h4>
                        <div class="list-group">
                        {% for msg in messages %}
                            <div class="list-group-item mb-2 shadow-sm rounded">
                                <b>{{ msg[1] }}</b>
                                <span class="text-muted small">({{ msg[3] }})</span>
                                <p class="mb-0">{{ msg[2] }}</p>
                            </div>
                        {% else %}
                            <div class="alert alert-info">Hiç mesaj yok!</div>
                        {% endfor %}
                        </div>
                    </div>
                </div>
            </div>
        </div>
    </div>
</body>
</html>
''', messages=messages)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
