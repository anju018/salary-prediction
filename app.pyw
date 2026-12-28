from flask import Flask, render_template, request 

import joblib 
 

# Create Flask application 

app = Flask(__name__) 

  

# Load saved machine learning model (once, at startup) 

model = joblib.load("salary_model.pkl") 

  

# Home page 

@app.route("/", methods=["GET", "POST"]) 

def home(): 

    prediction = None 

    error = None 

  

    if request.method == "POST": 

        try: 

            # Get user input from the webpage 

            experience = float(request.form["experience"]) 

  

            if experience < 0 or experience > 50: 

                raise ValueError 

  

            # Make prediction 

            result = model.predict([[experience]]) 

            prediction = round(result[0], 2) 

  

        except ValueError: 

            error = "Please enter a valid experience between 0 and 50 years." 

  

    return render_template("index.html", prediction=prediction, error=error) 

  

if __name__ == "__main__": 

    app.run(host="0.0.0.0", port=5000) 