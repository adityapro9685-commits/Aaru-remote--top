
from flask import Flask, request, jsonify
from threading import Lock

app = Flask(__name__)

latest_output = "Waiting for Python output..."
lock = Lock()

@app.route("/")
def home():
    return """
    <html>
    <head>
        <title>AARU Remote Python</title>
        <meta name="viewport" content="width=device-width, initial-scale=1">
    </head>
    <body style="background:#101827;color:white;font-family:Arial;padding:25px">
        <h1>AARU REMOTE PYTHON 🚀</h1>
        <h3>Live Python Output</h3>
        <pre id="output">Waiting...</pre>
        <script>
        async function update() {
            try {
                const response = await fetch('/output');
                const data = await response.json();
                document.getElementById('output').textContent = data.output;
            } catch (error) {}
        }
        update();
        setInterval(update, 1000);
        </script>
    </body>
    </html>
    """

@app.route("/output")
def output():
    with lock:
        return jsonify(output=latest_output)

@app.route("/publish", methods=["POST"])
def publish():
    global latest_output
    data = request.get_json(silent=True) or {}
    with lock:
        latest_output = str(data.get("output", ""))[:10000]
    return jsonify(status="success")
  
