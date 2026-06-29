from flask import Flask ,render_template,request
app=Flask(__name__)
from model.model import model
    

@app.route('/')
def home():
    return render_template('home.html')

@app.route('/submit',methods=['POST'])
def submit():
    if request.method=='POST':
        data=request.form['news']
        prediction=model(data)
        if prediction[0]==1:
            return render_template('output.html',result="The news is Fake")
        else:
            return render_template('output.html',result="The news is Real")

app.run(debug=True,port=5000)