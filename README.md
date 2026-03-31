
## Problem Statement
Spam messages are a common issue in digital communication. This project aims to automatically detect and filter spam messages.

## Technologies Used
- Python
- Pandas
- Scikit-learn
- TF-IDF Vectorization
- Naive Bayes Algorithm

## How It Works
1. Text messages are converted into numerical form using TF-IDF
2. A Naive Bayes model is trained on the dataset
3. The model predicts whether a message is spam or not

## How to Run
```bash
pip install -r requirements.txt
python train.py
python app.py
Example

Input: "Win a free iPhone now"
Output: spam

Project Structure
train.py → trains model
app.py → predicts messages
model/ → saved model files
data/ → dataset
Learning Outcome

Learned how machine learning can be used for text classification and spam detection.


---

# 🔹 3. Create Your Project Report (VERY IMPORTANT)

Use this structure (write in Word/PDF):

### Title  
Spam Message Classifier using Machine Learning

### 1. Introduction  
Spam messages are increasing in digital communication. This project aims to detect spam automatically using machine learning.

### 2. Problem Statement  
Manual identification of spam messages is inefficient and time-consuming.

### 3. Objective  
To build a model that classifies messages as spam or ham.

### 4. Methodology  
- Data collection (SMS dataset)  
- Text preprocessing using TF-IDF  
- Model training using Naive Bayes  

### 5. Implementation  
The model is trained using `scikit-learn` and saved using `pickle`.  
User inputs a message, and the system predicts its category.

### 6. Results  
The model successfully classifies messages into spam and ham.

(Add screenshot here)

### 7. Challenges  
- Small dataset  
- Limited preprocessing  

### 8. Conclusion  
Machine learning provides an effective way to detect spam messages.

### 9. Future Scope  
- Improve accuracy with larger dataset  
- Add web interface  

---

# 🔹 4. Push to GitHub (Marks depend on this)

Run:

```bash
git init
git add .
git commit -m "Initial commit - spam classifier"
git commit -m "Added training and prediction scripts"
git commit -m "Final working project"