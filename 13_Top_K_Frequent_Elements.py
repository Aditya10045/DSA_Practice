# finding the elements which occur most grequently and returing top k of them, here bucket sort was used, bucket sort is basically a sorting algorithm which sorts elements by putting them in different buckets based on their frequency and then traversing the buckets from highest frequency to lowest frequency to get the required elements.
class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]: # func to find top k elements parameter given is array nums
        count = {} # taking an empty dict called count to store the number of occurances of each element    
        freq= [[] for i in range(len(nums)+1)] # creating empty buckets corresponding to each element in the array where its count will be the index and number itself the value, this is because at max a number can occur len(nums)-1 times and minimum one time.
        for n in nums: # traversing each element in nums
            count[n]=1+count.get(n,0)# if n is already present in the dict then its value is incremented by 1 and if not then it is added to the dict with value 1.
        for n,c in count.items(): # traversing each key and value pair in the dict using items() .
            freq[c].append(n) # adding the number n to the bucket corresponding to its count c in the freq list.
        res = [] # taking an empty list called res to store the result
        for i in range(len(freq)-1,0,-1): # traversing the freq list from highest frequency to lowest frequency to get the required elements.
            for n in freq[i]:# traversing each element in the bucket corresponding to the frequency i.
                res.append(n)# adding the number with the highest frequency to res because we are traversing from largest to smallest  
                if len(res)==k: # if lenght of res is equal to k which is given in question, then it means res array has top k elements within it already.
                    return res # since res already has top k elements we return it as is.

#time complexity is O(n) because we are traversing the nums array once to get the count of each element and then traversing the freq list once to get the top k elements.
#space complexity is O(n) because we are using extra space to store the count of each element in the dict and also using extra space to store the buckets in the freq list.

sol = Solution()
print(sol.topKFrequent([1,1,1,2,2,3], 2))