nums=[0,1,2,2,3,0,4,2]#given array we need to remove or shift all instances of val to right side and return how many non val numbers are present
val=2
def removeElement(nums: list[int], val: int) -> int:
    k = 0 # we are taking k as a pointer variable to keep track of non-Val numbers
    for i in range(len(nums)): # we are traversing array one by one element
        if nums[i]!= val: # it checks if first element of array is not euqual to val provided above
            nums[k]=nums[i] # if not equal condition is true then it will swap the element in i position with k position and if both i and k are equal and the element is non-val then it will swap with itself
            k+=1 # incrementing k by 1 after one swap
    return k # # returning after swaping val elements with non-val elements such that every non-val elements is in the begining and counting only them and not val elements
print(removeElement(nums,val))
#Time complexity of this code is O(n) where n is the length of the array as we traverse entite array once.
#Space complexity of this code is O(1) as we are not using any extra space for storing elements.
        
