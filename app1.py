from flask import flask
app=Flask(__name__)
@app.route('/')
def home():
return"welcome to lab"
if__name__=='__main__',
