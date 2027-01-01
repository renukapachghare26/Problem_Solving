import math 
class Solution:
    def quadraticRoots(self,a,b,c):

        d = b * b - 4 * a * c
        if d < 0:
           return[-1]

        roots = math.floor((-b + root) / (2 * a))
        roots = math.floor((-b - root) / (2 * a))

        return [max(x1,x2), min(x1,x2)]