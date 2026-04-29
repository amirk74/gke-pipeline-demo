from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <html>
      <head>
        <title>Pipeline Demo UI 123</title>
        <style>
          body {
            font-family: Arial, sans-serif;
            margin: 40px;
            background: #f7f7f7;
          }
          .box {
            background: white;
            border: 1px solid #ddd;
            padding: 24px;
            border-radius: 8px;
            max-width: 700px;
          }
          h1 {
            color: #333;
          }
          .status {
            color: green;
            font-weight: bold;
          }
        </style>
      </head>
      <body>
        <div class="box">
          <h1>Pipeline Demo UI</h1>
          <p>This UI was deployed to GKE using a Cloud Build pipeline.</p>
          <p class="status">Status: OK</p>
        </div>
      </body>
    </html>
    """

@app.route("/healthz")
def healthz():
    return "ok", 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
# ui trigger test Wed Apr 29 04:27:23 PM UTC 2026
