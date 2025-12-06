import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.svm import SVC

# -----------------------------
# 1) Create dataset
# -----------------------------
data = {
    "hours": [1,2,3,4,5,6,7,8],
    "attendance": [40,45,50,55,60,65,75,85],
    "result": [0,0,0,0,1,1,1,1]    # 0=Fail, 1=Pass
}

df = pd.DataFrame(data)

X = df[["hours", "attendance"]].values
y = df["result"].values

# -----------------------------
# 2) Train SVM
# -----------------------------
model = SVC(kernel="linear")
model.fit(X, y)

# -----------------------------
# 3) Plot points
# -----------------------------
plt.scatter(df["hours"], df["attendance"], c=df["result"], cmap="bwr")
plt.xlabel("Hours Studied")
plt.ylabel("Attendance (%)")

# -----------------------------
# 4) Draw SVM decision boundary
# -----------------------------
w = model.coef_[0]
b = model.intercept_[0]

# Create line for boundary
x_line = np.linspace(0, 10, 100)
y_line = -(w[0]/w[1]) * x_line - b/w[1]

plt.plot(x_line, y_line, label="Decision Boundary")

plt.legend()
plt.title("SVM - Pass/Fail Classification")
plt.show()
"""SVM is a classification model that works by creating boundaries (hyperplanes).
 These boundaries divide the data in such a way that new values 
can be predicted easily based on which side of the boundary they fall."""