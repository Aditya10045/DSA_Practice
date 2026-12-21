nums=[1,2,3,1] # array which we have to check for duplicate elements
def containsDuplicate(nums):
    hset=set() # hset is the name of a set which is a data structure which can only store unique values and it is used to check for duplicates
    for n in nums: # this for loop will access elements in nums array
        if n in hset: # if the element within array is already present in hset it is returned true beacsue set has only unique elements so if it already exists inside set then that number is duplicate element in the array
            return True
        hset.add(n) # here we are adding elements into the empty set one by one and for sets add func is used unlike append func for lists
    return False # if after all iterations no duplicate element is found .
print(containsDuplicate(nums))
#Time Complexity: O(n) because we are traversing the list containing n elements only once.
#Space Complexity: O(n) because we are storing n elements in the set.
