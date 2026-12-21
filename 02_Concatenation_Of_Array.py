nums=[1,2,1] # array that needs to be concatenated
def getConcatenation(nums):
    ans = [] # empty list to store conactenated array
    for i in range(2):# for loop with i variable and range is 2 because it needs to append the same thing twice and range func is 0,1 like that
        for n in nums: # this is accessing elements within nums array like 1,2,1
            ans.append(n) # adding elements to ans list and using append because it is list
    return ans # returning concatenated array
print(getConcatenation(nums))
#Time Complexity: O(n) because we are traversing the list containing n elements only once.
#Space Complexity: O(n) because we are storing n elements in the ans list.
