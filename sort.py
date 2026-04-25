#bubble sort
print("-----------------------------Bubble----------------------------")
class Solution:
    def sortArray(self, nums):
        n = len(nums)

        for i in range(n):
            isSwap = False
            for j in range(n-i-1):
                if nums[j]>nums[j+1]:

                    temp = nums[j]
                    nums[j] = nums[j+1]
                    nums[j+1] = temp
                    isSwap = True

            if not isSwap:
                break
                
        return nums
obj = Solution()
print(obj.sortArray([1,5,66,7,2,88,7435,32,1,5,678,54,2,44,21,3]))


print("---------------------------------Insertion----------------------------------------")
#insertion sort
class Solution:
    def sortArray(self, nums):
        n = len(nums)

        for i in range(1,n):
            key = nums[i]
            j = i-1
            while j>=0 and nums[j]>key:
                nums[j+1]=nums[j]
                j-=1
            nums[j+1] = key
        return nums
obj = Solution()
print(obj.sortArray([1,5,66,7,2,88,7435,32,1,5,678,54,2,44,21,3]))

print("------------------------------------------Selection----------------------------------------------")
#selection sort

class Solution:
    def sortArray(self, nums):
        n = len(nums)

        for i in range(n):
            mn = nums[i]
            ind = i
            for j in range(i+1,n):
                if nums[j]<mn:
                    mn = nums[j]
                    ind = j
            
            temp = nums[i]
            nums[i] = nums[ind]
            nums[ind] = temp

        return nums

obj = Solution()
print(obj.sortArray([1,5,66,99,42,59,3,589,21,54,77,89,2,122,45,5,7,89]))

print("---------------------------------------Merge Sort-------------------------------------------")
#merge sort
class Solution:

    def merge(self, nums, l, mid, r):
        a = []
        b = []

        for i in range(l, mid + 1):
            a.append(nums[i])

        for i in range(mid + 1, r + 1):
            b.append(nums[i])

        i, j, k = 0, 0, l

        while k <= r:
            if j == len(b):
                nums[k] = a[i]
                i += 1

            elif i == len(a):
                nums[k] = b[j]
                j += 1

            elif a[i] < b[j]:
                nums[k] = a[i]
                i += 1

            else:
                nums[k] = b[j]
                j += 1

            k += 1

    def mergeSort(self, nums, l, r):

        # Base case
        if l >= r:
            return

        mid = (l + r) // 2

        self.mergeSort(nums, l, mid)
        self.mergeSort(nums, mid + 1, r)

        self.merge(nums, l, mid, r)

    def sortArray(self, nums):
        self.mergeSort(nums, 0, len(nums) - 1)
        return nums


obj = Solution()
print(obj.sortArray([1,5,66,99,42,59,3,589,21,54,77,89,2,122,45,5,7,89]))

print("------------------------------------Quick Sort---------------------------------------")
#QUICK SORT

class Solution:
    def partition(self,nums,l,r):
        key = nums[r]
        start = l

        for i in range(l,r+1):
            if nums[i]<=key:
                temp = nums[i]
                nums[i] = nums[start]
                nums[start] = temp
                start +=1

        return start-1

    def quickSort(self,nums,l,r):
        #base case

        if l>=r:
            return

        p = self.partition(nums,l,r)

        self.quickSort(nums,l,p-1)
        self.quickSort(nums,p+1,r)

    def sortArray(self,nums):
        n = len(nums)
        self.quickSort(nums,0,n-1)

        return nums
obj = Solution()
print(obj.sortArray([1,5,66,99,42,59,3,589,21,54,77,89,2,122,45,5,7,89]))

print("------------------------------------Counting Sort--------------------------------------------")

#counting sort
class Solution:
    def sortArray(self,nums):
        n = len(nums)
        mx = max(nums)

        freq = [0]*(mx+1)

        for i in nums:
            freq[i]+=1

        nums = []

        for i in range(0,mx+1):
            while freq[i]>0:
                nums.append(i)
                freq[i]-=1

        return nums
obj = Solution()
print(obj.sortArray([1,5,66,99,42,59,3,589,21,54,77,89,2,122,45,5,7,89]))

print("--------------------------------------------------------------------------------------")