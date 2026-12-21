nums = [2, 1, 5, 3]  # input array
target = 4
def twoSum(nums, target):
    pmap = {} #hashmap to store the numbers and their indices
    for i, n in enumerate(nums): # for loop in which i is for index and n is the number and enumerate isto get index and value at the same time
        need = target - n # calculate the number needed to reach the target
        if need in pmap: # if number already exists in the hashmap then return the index of that number and the current index
            return [pmap[need], i]
        pmap[n] = i # add number to hashmap
    return None
print(twoSum(nums, target))
#Time Complexity: O(n) because we are traversing the list containing n elements only once.
#Space Complexity: O(n) because we are storing n elements in the hashmap.
