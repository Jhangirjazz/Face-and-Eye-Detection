from sklearn.linear_model import LinearRegression;
import numpy as np


x = np.array([[1], [2], [3], [4], [5]])
y = np.array([2,4,6,8,10])


model = LinearRegression()
model.fit(x,y)

test_input = np.array([[5]])

prediction = model.predict(test_input)
print("prediction for input 5 is: " , prediction)