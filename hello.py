from flask import Flask

xapp = Flask(__name__)

@app.route('/hello')
def hello():
    return 'hello world'

app.run()
