from flask import Flask, escape, request, render_template
import pickle

vector = pickle.load(open("vectorizer.pkl",'rb'))
model = pickle.load(open("phishing.pkl",'rb'))
app = Flask(__name__)

@app.route('/')
def home():
    return render_template("index.html")
 
@app.route('/prediction',methods=['GET','POST'])
def prediction():
    if request.method == "POST":
        job = (request.form['job'])
        print(job)
        predict = model.predict(vector.transform([job]))[0]
        print(predict)

        return render_template("prediction.html",prediction_text="Job Url is->{}".format(prediction))
    else:
        return render_template("prediction.html") 

if __name__=='__main__':
    app.run()