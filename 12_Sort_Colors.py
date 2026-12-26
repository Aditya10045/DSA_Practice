# 3 different colors of 0,1,2 given and we must group all together, usually sorting is enough especially bucket sort, but partition technique of quick sort can get the job done in single pass
class Solution: # solution class
    def sortColors(self, nums: list[int]) -> None: # func to sort colors, takes in object and nums array which need to be sorted by colors
        """ # we are not supposed to return anything and modify it according to question requirements
        Do not return anything, modify nums in-place instead.
        """
        l,r = 0,len(nums)-1 # l is the left pointer whcih will traverse array from left which is why it starts at index 0, r is right pointer which will traverse from the right hence last index starting
        i=0 # i is the current pointer which will swap with left or right depending on color

        def swap(i,j): # a swap func to make it easier to write
            tmp = nums[i] # a variable called tmp is taken and value of nums[i] is added in it
            nums[i] = nums[j] # now value of nums[j] is added in empty nums[i]
            nums[j] = tmp # now value in tmp which originially belonged to nums[i] is placed in nums[j] hence swapping nums[i] and nums[j]
        
        while i<=r: # a while loop to traverse all elements in array from left to right
            if nums[i]==0: # checking if current element matches color 0
                swap(l,i) # if yes then it is swapped with the left most element and in sucessive iteration all 0's will be on the left
                l+=1 # incrementing left pointer to the next position as zero is already placed in the leftmost hence this will become new leftmost
            elif nums[i]==2: # checking if current value is actually equal to 2 instead of 0.
                swap(i,r) # if yes then swapped with right most element pointed by r and in successive iterations all 2's will be on right side. 
                r-=1 # decrementing right pointer to the next position as 2 is already placed in the rightmost hence this will become new rightmost.
                i-=1 # decrementing current pointer because we need to check the value which was swapped from rightmost position to current position because it can be 0 or 2 and we need to swap it with left or right respectively.
            i+=1 # incrementing current pointer to check next element in the array.
#time complexity is O(n) because we are traversing the array only once and swapping elements in place.
#space complexity is O(1) because we are not using any extra space to store elements and swapping is done in place.
sol = Solution()
nums = [2, 0, 2, 1, 1, 0]

sol.sortColors(nums)

print(nums)