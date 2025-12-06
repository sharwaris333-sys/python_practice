#Basically we used decision tree model which is used to learn rules from data set
#panada library used to convert iris dataset in table which divides feature speacies
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score
#load the dataset
#which load in proper table format
df = pd.read_csv("iris.csv")
print(df.head())
X = df.drop("species", axis=1)  # Features it will consume feature means data which model lerans
y = df["species"]               # Labels it will predicts the species of flowers

print(X.head())
print(y.head())
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
#train and test is used for traing and testing(accuracy) the model
#0.2 test sixe which means 20%data kept for testing

print(X_train.shape, X_test.shape)
#create a model and test it
model = DecisionTreeClassifier()#model
model.fit(X_train, y_train)#training(fit:the model learns rules from the training data.)
y_pred = model.predict(X_test)#predict:let model predict from based trained data
#checks accuracy of code
accuracy = accuracy_score(y_test, y_pred)
print("Accuracy:", accuracy)
# Example flower: sepal_length=5.1, sepal_width=3.5, petal_length=1.4, petal_width=0.2
new_flower = [[5.1, 3.5, 1.4, 0.2]]
prediction = model.predict(new_flower)
print("Predicted species:", prediction[0])
