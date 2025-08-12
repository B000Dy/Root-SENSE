import webbrowser
from threading import Timer
from flask import Flask
import os

app = Flask(__name__)

def open_browser():
    webbrowser.open_new("http://127.0.0.1:5000")

if __name__ == '__main__':
    # Delay browser opening by 1 second to ensure server starts
    Timer(1, open_browser).start()
    app.run(debug=False)