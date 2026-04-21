import numpy as np
from sklearn.tree import DecisionTreeClassifier

X = np.array([[-1, -1], [-2, -1], [-3, -2],
              [1, 1], [2, 1], [3, 2]])

X1 = np.array([[-1, -1], [-2, -1], [-3, -2],
              [-1, -1], [-2,-1], [-3, -1]])

y = [0, 0, 0, 1, 1, 1]

model = DecisionTreeClassifier()

model.fit(X, y)

pred = model.predict(X)
print("Предсказания:", pred)
print(model.predict(X1))
