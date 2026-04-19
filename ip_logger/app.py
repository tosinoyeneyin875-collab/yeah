from flask import Flask, request
import datetime

app = Flask(__name__)

@app.route('/')
def log_ip():
    ip = request.remote_addr
    timestamp = datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    with open('ip_log.txt', 'a') as f:
        f.write(f'{timestamp} - {ip}\n')
    return 'IP logged'

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)