class tree:
    def __init__(self, data):
        self.left = None
        self.right = None
        self.data = data
    def PrintTree(self):
        print(self.data)

    def AddLeft(self, left):
        if left.data != self.data:
            if left.data < self.data:
                if self.left is None:
                    self.left = left
                else:
                    self.left.insert(left)
    def AddRight(self, right):
        if right.data != self.data:
            if right.data < self.data:
                if self.right is None:
                    self.right = right
                else:
                    self.right.insert(right)

tr = tree(6)
vetv = tree(3)
vetv2 = tree(2)
tr.PrintTree()
tr.AddLeft(vetv)
print(tr.left.data)
tr.left.AddRight(vetv2)
print(tr.left.right.data)



class Tree:
    def __init__(self,name, left=None,right=None):
        self.name = name
        self.left = left
        self.right = right
t = Tree('a', Tree('b', 'd', 'e'), Tree('c', 'f'))
print(t.left.right)


import math

class trigonometric:
    def init(self):
        pass
    def cos(self, x):
        return math.cos(x)
    def sin(self, x):
        return math.sin(x)
    def tan(self, x):
        return math.tan(x)
    def asin(self, x):
        return math.asin(x)
    def acos(self, x):
        return math.acos(x)
    def atan(self, x):
        return math.atan(x)
    def toradian(self, x):
        return (x*math.pi)/180.0

teacher = trigonometric()
print(teacher.cos(teacher.toradian(60)))
print(teacher.sin(teacher.toradian(30)))
print(teacher.tan(teacher.toradian(45)))