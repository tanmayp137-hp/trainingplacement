import pandas as pd 
import numpy as np
import seaborn as sns
import sklearn
import matplotlib.pyplot as plt
 #displaying he data
data = pd.read_csv(r"C:\Users\tanma\Downloads\college_student_management_data udated.csv")
print(data.head())
median_age = data["age"].median()
#finding missing values
print(f"missing values in age : {data['age'].isnull().sum()}")
#handling missing values
data["age"] = data["age"].fillna(data["age"].mean())
print(f"missing values in age : {data['age'].isnull().sum()}")
print(data["age"])

# scaling the age column
from sklearn.preprocessing import MinMaxScaler

scaler = MinMaxScaler()
data["age"] = scaler.fit_transform(data[["age"]])
print(data["age"])

from sklearn.preprocessing import LabelEncoder

#encoding categorical data 
encoder = LabelEncoder()
data["gender"] = encoder.fit_transform(data["gender"])

print(data["gender"])

#checking for outliers in the age column using IQR method
Q1 = data["age"].quantile(0.25)
Q3 = data["age"].quantile(0.75)

IQR = Q3 - Q1

lower_limit = Q1 - 1.5 * IQR
upper_limit = Q3 + 1.5 * IQR

print("Minimum Value (Lower Limit):", lower_limit)
print("Maximum Value (Upper Limit):", upper_limit)

#boxplot to visualize outliers
plt.figure(figsize=(8,3))
sns.boxplot(x=data["age"])

plt.title("Box Plot of Age")
plt.show()