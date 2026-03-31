import pickle

# Load model
model = pickle.load(open("model/model.pkl", "rb"))
vectorizer = pickle.load(open("model/vectorizer.pkl", "rb"))

# Input
msg = input("Enter a message: ")

# Transform
msg_vector = vectorizer.transform([msg])

# Predict
prediction = model.predict(msg_vector)

print("Prediction:", prediction[0])