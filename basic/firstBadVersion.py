class Solution:
    def firstBadVersion(self, n):
        left = 1
        right = n
        first_bad = n

        while left <= right:
            mid = (left + right) //2

            if isBadVersion(mid):
                first_bad = mid
                right = mid - 1
            else:
                left = mid +1
        return first_bad
