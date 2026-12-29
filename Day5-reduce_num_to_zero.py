class Solution(object):
    def numberOfSteps(self, n):
        count = 0
        while n > 0:
            if n%2 == 0:
                n=n // 2
            else:
                n=n-1
            count += 1
        return count
n = int(input("Enter a number: "))
obj = Solution()
result = obj.numberOfSteps(n)
print("Number of steps:", result)
