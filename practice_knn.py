import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier

# Example dataset
data = pd.DataFrame({
    'Math': [50, 30, 70, 20],
    'Science': [60, 40, 80, 30],
    'Result': ['Pass', 'Fail', 'Pass', 'Fail']
})

# Features and labels
X = data[['Math', 'Science']]
y = data['Result']

# Split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=1)

# KNN model
model = KNeighborsClassifier(n_neighbors=3)
model.fit(X_train, y_train)

# Accuracy
print("Accuracy:", model.score(X_test, y_test))

# Predict new student
new_student = [[60, 70]]
prediction = model.predict(new_student)
print("Prediction:", prediction[0])
