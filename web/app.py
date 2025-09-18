from flask import Flask
import psycopg2, redis

app = Flask(__name__)

@app.route('/')
def hello():
    return "Hello from Flask! DB & cache should be reachable."

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
