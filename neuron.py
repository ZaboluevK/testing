import numpy as np

def perceptron(x, w):
    result = np.dot(x, w)
    print(result)
    return 1 if result >= 0 else -1

# вход (например: [рост, вес])
x = np.array([170, 70])

# веса
w = np.array([0.1, -0.2])



from sklearn.neural_network import MLPClassifier

X = [[0,0], [0,1], [1,0], [1,1]]
y = [0, 1, 1, 0]

model = MLPClassifier(max_iter=1000)
model.fit(X, y)

print(model.predict([[1, 0]]))

