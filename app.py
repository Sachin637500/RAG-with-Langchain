from flask import Flask,request,url_for,Response

app=Flask(__name__)

@app.route('/',methods=['GET','POST'])

def Home():
    return '''enter the question<input type="text" name"query"><br><br>
<input type="submit" name="Submit">'''