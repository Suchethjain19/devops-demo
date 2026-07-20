from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <h1>Welcome to DevOps</h1>
       
    <h2>Version 1</h2>
      <h3>SuchethJain</h3>
    """

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
