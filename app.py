from flask import Flask,request,url_for,Response

app=Flask(__name__)

@app.route('/',methods=['GET','POST'])

def Home():
    return ''''<h1>Home page</h1>'''