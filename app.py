from flask import Flask,render_template
app=Flask(__name__)#create obj
@app.route('/')#link - url
def home():
    return render_template('index.html')  #initial router called, return the response

if __name__=='__main__':
    app.run(debug=True)
    