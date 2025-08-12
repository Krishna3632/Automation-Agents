from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route('/test', methods=['GET'])
def test_endpoint():
       return jsonify({"message": "Test endpoint is working!"})

if __name__ == "__main__":
    app.run(debug=True)