def qSumZ(Z):
    return sum(Z)

def sorting(Z):
    return sorted(range(len(Z)), key=lambda k: Z[k])

def exchangeScheme(oldX, oldY, sortedId):
    X = [0 for _ in range(4)]
    Y = [0 for _ in range(4)]

    X[2] = oldX[sortedId[2]]
    X[3] = oldX[sortedId[2]]
    X[0] = oldX[sortedId[0]]
    X[1] = oldX[sortedId[1]]

    Y[0] = oldY[sortedId[2]]
    Y[1] = oldY[sortedId[2]]
    Y[2] = oldY[sortedId[0]]
    Y[3] = oldY[sortedId[1]]

    return X, Y

def evoStep(X, Y, Z):
    _, minId = min((value, idx) for idx, value in enumerate(Z))

    X = X[:]
    Y = Y[:]
    Z = Z[:]

    X.pop(minId)
    Y.pop(minId)
    Z.pop(minId)

    return X, Y, Z

def evoSteps(X, Y, qZ, stepsNum=4):
    results = []

    for _ in range(stepsNum):
        arrZ = [qZ(X[i], Y[i]) for i in range(len(X))]
        X, Y, Z = evoStep(X, Y, arrZ)
        X, Y = exchangeScheme(X, Y, sorting(Z))
        results.append([X[:], Y[:], arrZ[:], qSumZ(arrZ)])

    return X, Y, results

# 8 вариант
def qZ(x, y):
    return (x - 3*y - 3) / (x**2 + 2*y**2 + 1)

X = [-5, -3, -2, -1]
Y = [-1, -2, 0, 1]

X_res, Y_res, results = evoSteps(X, Y, qZ, 4)

final_scores = [qZ(X_res[i], Y_res[i]) for i in range(4)]

print("Итоговые X:", X_res)
print("Итоговые Y:", Y_res)
print("Качества:", final_scores)
print("Максимальное качество:", max(final_scores))
print("Общее качество популяции:", sum(final_scores))