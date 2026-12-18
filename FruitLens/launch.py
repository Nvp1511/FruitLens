import webbrowser
from werkzeug.serving import make_server
from app import app

if __name__ == "__main__":
    server = make_server("127.0.0.1", 5050, app, threaded=True)
    print("FruitLens http://127.0.0.1:5050 | Ctrl+C to stop")
    webbrowser.open("http://127.0.0.1:5050")
    server.serve_forever()
