from flask import Flask, jsonify
import datetime, socket

app = Flask(__name__)
#app.config['SERVER_NAME'] = 'localhost:5000'


@app.route('/api/v1/details')

def details():
    return jsonify({
        "message": "hello world",
        "hostname": socket.gethostname(),
        "date": datetime.datetime.now().strftime("%d-%m-%Y"),
        "time": datetime.datetime.now().strftime("%I:%M:%S%p on %A")
    })

@app.route('/api/v1/healthz')
def healthz():
    return jsonify({'status': 'running'}), 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', debug=True   )

# '/api/v1/details'
# '/api/v1/healthz'

