# from flask import Flask, request,jsonify
# import joblib

# app = Flask(__name__)
# model = joblib.load('model.pkl')

# @app.route("/predict",methods=["POST"])
# def predicted_salary():
#     data == request.get_json()
#     exp = data("experience")

#     # making prediction
#     predication = model.predict([[exp]])[0]

#     return jsonify({'experience ': exp ,'predicted_salery':int(predication)})


# if __name__  == "__main__":
#     app.run(debug=True)




from flask import Flask, request, jsonify
import pickle # Swapped to pickle to match train.py

app = Flask(__name__)

# Load the model we trained earlier
with open('model.pkl', 'rb') as file:
    model = pickle.load(file)

@app.route("/", methods=["GET"])
def home():
    return "Welcome to the ML API! The server is running perfectly."
def predict_salary(): # Renamed slightly for clarity
    # 1. Get the JSON data from the user's request
    data = request.get_json()
    
    # 2. Extract the experience value
    exp = data["experience"]

    # 3. Make the prediction (the model expects a 2D list, like [[5]])
    prediction = model.predict([[exp]])[0]

    # 4. Return the result as JSON
    return jsonify({
        'experience': exp,
        'predicted_salary': int(prediction) # fixed the spelling of salary!
    })

if __name__ == "__main__":
    # Runs the app on port 5000 by default
    app.run(debug=True, use_reloader=False)