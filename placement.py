import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression

# Load dataset
data = pd.read_csv("placement.csv")

# Separate features (X) and label (y)
X = data[["cgpa", "projects"]]
y = data["placed"]

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=5)

# Create model
model = LogisticRegression()

# Train model
model.fit(X_train, y_train)

# Print accuracy
print("Accuracy:", model.score(X_test, y_test))

# Predict a new student
new_student = [[8.0, 2]]  # CGPA=8.0, Projects=2
prediction = model.predict(new_student)

print("Placed (1=yes, 0=no):", prediction[0])
