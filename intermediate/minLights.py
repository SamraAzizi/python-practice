class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        diff = [0] * (n + 1)
        for i in range(n):
            if lights[i] > 0:
                L = max(0, i - lights[i])
                R = min(n - 1, i + lights[i])
                diff[L] += 1
                diff[R + 1] -= 1
        covered = [False] * n
        