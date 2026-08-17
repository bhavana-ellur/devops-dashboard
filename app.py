from flask import Flask, render_template, jsonify, request, redirect, session
import os
import redis
import socket
import datetime
import platform
import psutil


app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY")  

r = redis.Redis(host='redis', port=6379)

start_time = datetime.datetime.now()


USERNAME = os.environ.get("ADMIN_USERNAME")
PASSWORD = os.environ.get("ADMIN_PASSWORD")



@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        user = request.form['username']
        pwd = request.form['password']

        if user == USERNAME and pwd == PASSWORD:
            session['logged_in'] = True
            return redirect('/')
        else:
            return "Invalid credentials"

    return render_template("login.html")


@app.route('/logout')
def logout():
    session.pop('logged_in', None)
    return redirect('/login')



@app.route('/')
def home():
    if not session.get('logged_in'):
        return redirect('/login')

    r.incr('hits')

    now = datetime.datetime.now().strftime("%H:%M:%S")
    ip = request.remote_addr

    r.lpush("logs", f"{ip} visited at {now}")
    r.ltrim("logs", 0, 9)

    return render_template("index.html")


@app.route('/about')
def about():
    if not session.get('logged_in'):
        return redirect('/login')
    return render_template("about.html")


@app.route('/logs')
def logs():
    if not session.get('logged_in'):
        return redirect('/login')

    logs = r.lrange("logs", 0, -1)
    logs = [log.decode('utf-8') for log in logs]
    return render_template("logs.html", logs=logs)



@app.route('/api/stats')
def stats():
    count = int(r.get('hits') or 0)

    uptime = datetime.datetime.now() - start_time

   
    cpu = psutil.cpu_percent(interval=None)
    memory = psutil.virtual_memory().percent

   
    if cpu < 50:
        health = "Healthy"
    elif cpu < 80:
        health = "Warning"
    else:
        health = "Critical"

    return jsonify({
        "visitors": count,
        "container": socket.gethostname(),
        "time": datetime.datetime.now().strftime("%H:%M:%S"),
        "status": "Running",
        "os": platform.system(),
        "uptime": str(uptime).split('.')[0],
        "cpu": cpu,
        "memory": memory,
        "health": health
    })


if __name__ == '__main__':
    app.run(host="0.0.0.0", port=5000)