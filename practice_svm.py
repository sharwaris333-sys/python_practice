import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.svm import SVC

# -----------------------------
# 1) Create a simple dataset
# -----------------------------
data = {
    "hours": [1,2,3,4,5,6,7,8],
    "attendance": [40,45,50,55,60,65,75,85],
    "result": [0,0,0,0,1,1,1,1]    # 0 = Fail, 1 = Pass
}

df = pd.DataFrame(data)

# Features and label
X = df[["hours", "attendance"]]
y = df["result"]

# -----------------------------
# 2) Split dataset
# -----------------------------
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=1
)

# -----------------------------
# 3) Create SVM model
# -----------------------------
model = SVC(kernel="linear")  # linear SVM SVC(kernel="linear")
#means we want a straight line to separate pass/fail

# Train the model
model.fit(X_train, y_train)#This is SVM learning from past students.

# -----------------------------
# 4) Show accuracy
# -----------------------------
print("Accuracy:", model.score(X_test, y_test))

# -----------------------------
# 5) Predict new student
# -----------------------------
new_student = [[5.5, 62]]  # hours=5.5, attendance=62%
prediction = model.predict(new_student)
"""5️⃣ model.predict()
We give a new student's hours + attendance → model tells pass/fail."""
print("Pass (1) or Fail (0):", prediction[0])
