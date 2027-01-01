import math 

class Solution:
    def quadraticRoot(self,a ,b,c):

        d = (b ** 2) - (4 * a * c)
        if d < 0:
            return [-1]

        root = math.sqrt(d)

        x1 = math.floor((-b + root) / (2 * a))
        x2 = math.floor((-b - root) / (2 * a))
        return [max(x1, x2), min(x1, x2)]

a = int(input("Enter the value of a: "))
b = int(input("Enter the value of b: "))
c = int(input("ENter the value of c: "))


if a == 0:
    print("The value of a cannot be zero")
else:
     result = Solution().quadraticRoot(a,b,c)

     if result == [-1]:
         print("Imagenary Roots")

     else:
         print("Roots: ",  result[0], result[1])