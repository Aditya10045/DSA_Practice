# find product of all elements in the array except self without using division operator and in O(n) time complexity and O(1) space complexity.
class Solution: # class to find product of all elements in the array except self 
    def productExceptSelf(self, nums: list[int]) -> list[int]: # func to find product of all elements in the array except self with nums as parameter which is the given array.
        res = [1] * len(nums) # initializing a result array with 1s of the same length as nums because we will be multiplying the elements of nums to it and if we initialize it with 0s then the product will always be 0.
        prefix = 1 # initializing a prefix variable to 1 because we will be multiplying the elements of nums to it and if we initialize it with 0 then the product will always be 0.
        for i in range(len(nums)): # for loop to traverse the nums array and multiply the elements of nums to the prefix variable and store the result in the res array.
            res[i] = prefix # storing the prefix variable in the res array at the current index because we will be multiplying the elements of nums to it and if we initialize it with 0 then the product will always be 0.
            prefix*=nums[i] # multiplying the elements of nums to the prefix variable to get the product of all elements to the left of the current index.
        postfix = 1 # initializing a postfix variable to 1 because we will be multiplying the elements of nums to it and if we initialize it with 0 then the product will always be 0.
        for i in range(len(nums)-1,-1,-1): # for loop to traverse the nums array in reverse and multiply the elements of nums to the postfix variable and store the result in the res array.
            res[i]*=postfix # multiplying the elements of nums to the postfix variable to get the product of all elements to the right of the current index and storing it in the res array at the current index because we will be multiplying the elements of nums to it and if we initialize it with 0 then the product will always be 0.
            postfix*=nums[i] # multiplying the elements of nums to the postfix variable to get the product of all elements to the right of the current index.
        return res # returning the res array which contains the product of all elements in the array except self.

# time complexity ovrall is O(n) because we are traversing the nums array twice and space complexity is O(1) because we are not using any extra space except for the res array which is of the same length as nums.
sol = Solution()
print(sol.productExceptSelf([1,2,3,4]))