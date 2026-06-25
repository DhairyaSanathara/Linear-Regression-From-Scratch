import pandas as pd
import numpy as np 
from sklearn.model_selection import train_test_split

data = pd.read_csv(r"D:\The_Angel_Path\AIML\Projects\Linear-Regression-From-Scratch\data\50_Startups.csv")

data.head()

data = pd.get_dummies(data, columns=["State"]) # For states we created dumines so we can apply model easily ( str-> int )

x = data.drop(columns=['Profit']).to_numpy()
y = np.array(data["Profit"])

print(x.shape)
print(y.shape)

n_features = x.shape[1]
print(n_features)

from sklearn.model_selection import train_test_split
x_train, x_test, y_train, y_test = train_test_split(x,y,test_size=0.09)

std = np.std(x_train[:,:3], axis=0)
mean = np.mean(x_train[:,:3], axis = 0)
x_train[:,:3] = (x_train[:,:3] - mean)/ std
x_test[:,:3] = (x_test[:,:3] - mean) / std