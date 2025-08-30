from flask import Flask , make_response
app = Flask(__name__)


@app.get("/")
def hello_world():
    response_text = 'Hello from flask'
    response = make_response(response_text)
    response.headers["Content-Type"] = "text/plain"
    return response