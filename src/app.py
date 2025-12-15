from flask import Flask, jsonify

app = Flask(__name__)

@app.route('/api/v1/details')

def details():
    return jsonify({
        "message": "hello world",
        "version": "1.0.0",
        "status": "running"
    })

@app.route('/api/v1/healthz')
def healthz():
    return jsonify({'status': 'running'}), 200

if __name__ == '__main__':
    app.run()

# '/api/v1/details'
# '/api/v1/healthz'