import numpy as np

def sigmoid(x):
    return 1 / (1 + np.exp(-x))

print(sigmoid(0))  # 0.5
print(sigmoid(1))  # 0.7310585786300049
print(sigmoid(-1)) # 0.2689414213699951
print(sigmoid(-10567)) # 2.561958567e-4600 (практически 0)
