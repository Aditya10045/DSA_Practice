nums=[3,2,3] # given array find majority element appearing in array, keep in mind majority simply doesnt mean most count it also means that the particcular element is present in more than half of the array
def majorityElement(self, nums: list[int]) -> int: # finding majority using only count i..e counting number of times each element appears and retruning max count element, this also works but bottom one is better
    count={} # taking empty dict or hashmap to store elements as key and their count as value.
    res,maxCount=0,0 # initializing res which is result and maxCount which is count to 0 so that it is easier to add and update them.
    for n in nums: #traversing each element in array
        count[n]=1+count.get(n,0) # fetching count of each element and  using get so that if element is not present in dict then it will return 0 and not error, so initially all are zero and we add 1 to whcih ever index n traverses
        if count[n] > maxCount: # checking if count of current element is the maximum.
            res = n # if count of current element is maximum then it is the result and stored in res
        maxCount=max(maxCount,count[n]) # updating maxCount to maximum of current maxCount and count of current element.
    return res # returning res as result as it would be after n has traversed the entire array and updated its count.
#Time complexity of this code is O(n) where n is the length of the array as we traverse entire array once.
# Space complexity of this code is O(n) as we are using extra space for storing elements in dict.            

def majorityElementBetter(self, nums: list[int]) -> int: # a better approah which uses the alogorithm called Boyer-Moore Voting Algorithm, in which we take first element and every time it appears in array we increase the count but every time any other elements appears we decrease the count until finally the majority element has a greater count, this only works for inputs in whcih more than half of array are majority element.
    res,count = 0,0 # initializing res which is result and count to 0.
    for i in nums: # traversing entire array using i
        if count ==0: # checking if currently count is 0
            res = i # if count is zero then we add that element to res for now and if count changes in the future we update res accordingly.
        count +=(1 if i == res else -1) # updating count by 1 if result equals current element or decreasing by -1 if not
    return res # after traversing the entire array the count of majority element will be more than zero and it will be stored in result as anything less the if loop skips.
#Time complexity of this code is O(n) where n is the length of the array as we traverse entire array once.
#Space complexity of this code is O(1) as we are not using any extra space for storing elements in dict or list.
        
