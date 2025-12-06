#Panda is a powerfull python library which is used to handle the data in form of table
#it keep data clean removes missing values and it filter sort and groups the data
import pandas as pd
data= {
    "Name":["A","B","C"],
    "Age":[10,20,30],
    "Marks":[20, 40, 60]
}
df = pd.DataFrame(data)
print(df)
#pd.Dataframe() this is function which creates a table using your data
#where df which considerd as a object of your table