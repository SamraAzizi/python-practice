class Solution:
    def bulbSwitch(self, n):
        res = 0
        i = 1
        while i * i <= n:
            res += 1
            i += 1
        return res
    ##or we can just do simple way 
        return n ** 0.5