from flask import Flask, request, render_template
import pickle


app = Flask(__name__)


vectorizer = pickle.load(open('vectorizer.pkl', 'rb'))
model = pickle.load(open('model.pkl', 'rb'))

@app.route('/', methods=['GET', 'POST'])
def home():
    prediction = None
    email_text = ""
    if request.method == 'POST':
        
        email_text = request.form.get('email_text')
        
        if email_text:
            
            text_vectorized = vectorizer.transform([email_text])
            
            
            result = model.predict(text_vectorized)[0]
            
            
            if result == 1:
                prediction = "This looks like a Phishing Email."
            else:
                prediction = "This looks like a Safe Email."
                
    return render_template('index.html', prediction=prediction, email_text=email_text)


if __name__ == '__main__':
    app.run(debug=True)