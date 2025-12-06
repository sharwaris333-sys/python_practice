
import pandas as pd

# Small dataset
data = {
    'Math': [80, 45, 70, 30, 90],
    'Science': [75, 40, 65, 25, 85],
    'English': [78, 50, 60, 30, 88],
    'Result': ['Pass', 'Fail', 'Pass', 'Fail', 'Pass']
}

# Convert to DataFrame
df = pd.DataFrame(data)
print(df)
#split features and target
X = df[['Math', 'Science', 'English']]  # Features
y = df['Result']                        # Target
#importing decision tree model
from sklearn.tree import DecisionTreeClassifier

# Create the model
model = DecisionTreeClassifier()

# Train the model
model.fit(X, y)
#making prediction 
# New student scores
new_student = [[60, 55, 65]]

prediction = model.predict(new_student)
print("Prediction for new student:", prediction[0])
#as per output given by panda library it learns the actual paattrn from data set
#and then it have predict the new student based on the rules or condition
