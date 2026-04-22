import pandas as pd
#Dataframe
print("/n-----DATAFRAME-----")
data = {
    "Emp_Id" : [101,102,103,104],
    "Name" : ['Aswin','Sangari','Dhiyaa','Dhiyaash'],
    "Department" : ['CSBS','CSE','AIDS','MECH'],
    "salary" : [80000,70000,90000,100000],
    "Experience" : [10,9,3,2]
}
df = pd.DataFrame(data)
print(df)





write a program to import and demo st bothb lin and logic regarnding and alogorith for a given dataset
1. vizualize result using graph
data from employee(salary,prize, prediction)



import pandas as pd
import numpy as numpy
import matlplotlib.pyplot as pyplot


#load R import dataset

data_set = pd.read_csv("Regression_Data.csv")
x = data_set.iloc[:, :-1].values #x will be be represented as a independent variable
y = data.set.iloc[:, :-1].values #y is dependent variable( dot values into convery array)

#splitting the data

from sklearn.module_selection import train_test_split
x_train,x_test,y_train,y_test = train_test_split(x,y,test_size=1/3,random_state=0)

#model
from sklearn.linear_model import LinearRegression
regressor = linearRegression()
regressor.fit(x_train,y_train)

# y = mx + c

# predictions 
y_pred_test = regressor.predict(x_test)
y_pred_test = regressor.predict(x_train)

# Graphical Data
plt.scatter(x_train,y_train,color = "green")
plt.plot(x_train,y_pred_test,color = "red")
plt.title("salary Vs Exp(Training Dataset)")
plt.xlabel("years of Exp")
plt.ylabel("salary (in Rupees)")

# Testing
plt.scatter(x_test,y_test,color ="blue")
plt.plot(x_train,y_pred_test,color="red")
plt.title("sal vs Exp(Test Ds)")
plt.xlabel
plt.ylabel
