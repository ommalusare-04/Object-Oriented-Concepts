
class Solution(object):
    def duplicateZeros(self, arr):
        n = len(arr)
        i = 0
        while i < n - 1:
            if arr[i] == 0:
                for j in range(n - 1, i, -1):
                    arr[j] = arr[j - 1]
                arr[i + 1] = 0
                i += 1
            i += 1


a = Solution()
arr = [1, 0, 2, 3, 0, 4, 5, 0]
a.duplicateZeros(arr)
print(arr)

