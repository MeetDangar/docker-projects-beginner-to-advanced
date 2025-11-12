from flask import Flask, jsonify, request
app = Flask(__name__)

@app.route('/')
def hello():
    return "Hello from Flask app in Docker!"

@app.route('/api/greet')
def greet():
    name = request.args.get('name','Meet')
    return jsonify(message=f"Hello, {name}!")

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
