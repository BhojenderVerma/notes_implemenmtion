# 1. Import the necessary tools
from sklearn.linear_model import LinearRegression
import pickle

# 2. Provide the data (Experience in years, Salary in currency)
experience = [[1], [2], [3], [4], [5], [6]]
salary = [10000, 20000, 30000, 40000, 50000, 60000]

# 3. Create the model
print("Initializing the Linear Regression model...")
model = LinearRegression()

# 4. Train the model (this is where it learns the pattern)
print("Training the model...")
model.fit(experience, salary)
print("Model trained successfully!")

# 5. Test it with a prediction (e.g., predict salary for 10 years of experience)
test_experience = [[10]]
predicted_salary = model.predict(test_experience)
print(f"Predicted salary for 10 years of experience: {predicted_salary[0]}")

# 6. Save the model so we can use it later
# We save it as a .pkl file, just like in your DVC architecture diagram!
with open('model.pkl', 'wb') as file:
    pickle.dump(model, file)
print("Model saved successfully as 'model.pkl'.")