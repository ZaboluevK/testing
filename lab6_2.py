from math import e

def probability(delta, T):
    return 100 * e ** (-delta / T)

def reductTemp(prevT):
    return 0.5 * prevT

def edgeLength(i, j, distances):
    return max(
        item[2]
        if ((item[0] == i and item[1] == j) or (item[1] == i and item[0] == j))
        else -1
        for item in distances
    )

def routeLength(V, distances):
    return sum(edgeLength(V[i], V[i + 1], distances) for i in range(len(V) - 1))

def routeOneReplacement(arrV, Z):
    arrV = arrV[:]
    arrV[Z[0] - 1], arrV[Z[1] - 1] = arrV[Z[1] - 1], arrV[Z[0] - 1]
    return arrV

def chooseRoute(distances, V, z, T, P):
    sumLength = routeLength(V, distances)

    for i in range(len(z)):
        newV = routeOneReplacement(V, z[i])
        newS = routeLength(newV, distances)
        deltaS = newS - sumLength

        if deltaS > 0:
            p = probability(deltaS, T)
            if p > P[i]:
                V = newV
                sumLength = newS
        else:
            V = newV
            sumLength = newS

        T = reductTemp(T)

    return V, sumLength

# 8 вариант
distances = [
    (1,2,19), (1,3,39), (1,4,35), (1,5,26), (1,6,18),
    (2,3,26), (2,4,33), (2,5,37), (2,6,14),
    (3,4,22), (3,5,41), (3,6,21),
    (4,5,22), (4,6,19),
    (5,6,24)
]

V = [1, 4, 2, 3, 5, 6, 1]
Z = [(5, 2), (4, 5), (2, 3), (3, 4)]
P = [88, 54, 24, 64]
T = 100

best_route, best_length = chooseRoute(distances, V, Z, T, P)

print("Лучший маршрут:", best_route)
print("Длина маршрута:", best_length)