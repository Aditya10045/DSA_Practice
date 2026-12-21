# sort an array without in built function and time complex should be nlogn, merge sort algorithm has been selected here but quick sort can also be used. In merge sort we divide the array into two halves and keep dividing until we reach single element in the array, then we combine them back in sorted order. This is done using recursion.
class Solution:
    def sortArray(self, nums: list[int]) -> list[int]:# sort array function to be called after creating object for solution class and passing array to it.

        def merge(arr,l,m,r): # merge func which will combine different array which were split during mergeSort
            left,right= arr[l:m+1],arr[m+1:r+1] # splitting the array into two halves left and right using mid value m and left index l and right index r.
            i,j,k=l,0,0 # i is the index of original array, j is index of left array and k is index of right array. which is why i is l

            while j < len(left) and k < len(right): # while loop to traverse both left and right arrays until either of them is completely traversed.
                if left[j] < right[k]: # if left array element is smaller than right array element.
                    arr[i]=left[j] # assigning the smaller element to the original array at index i .
                    j+=1 # incrementing the index of left array to point to next element in left array.
                else: # if right array element is smaller than left array element.
                    arr[i]=right[k] # assigning the smaller element to the original array at index i .
                    k+=1 # incrementing the index of right array to point to next element in right array.
                i+=1 # incrementing the index of original array to point to next element in original array.
            
            while j < len(left): # if left array is not completely traversed then we need to add the remaining elements of left array to original array.
                arr[i] = left[j]
                j+=1
                i+=1

            while k < len(right): # if right array is not completely traversed then we need to add the remaining elements of right array to original array.
                arr[i] = right[k]
                k+=1
                i+=1
             

        def mergeSort(arr,l,r): # merge sort func which will divide the array into two halves until we reach single element in the array.
            if l>=r: # if left index is greater than or equal to right index then we have reached single element in the array and we can return from the func because we don't need to divide it further.
                return
            m = (l+r)//2 # finding mid value of the array using left and right index.
            mergeSort(arr,l,m) # calling mergeSort func recursively to divide the left half of the array until we reach single element in the array.
            mergeSort(arr,m+1,r) # calling mergeSort func recursively to divide the right half of the array until we reach single element in the array.
            merge(arr,l,m,r) # calling merge func to combine the two halves of the array in sorted order.
        mergeSort(nums,0,len(nums)-1)# calling mergeSort func to divide the array into two halves until we reach single element in the array and then combine them back in sorted order.
        return nums # retruning the sorted array after all the recursive calls are completed and the array is sorted.

Sort = Solution()
print(Sort.sortArray([5,2,3,1]))

#Time complexity of merge sort is O(nlogn) because we are dividing the array into two halves until we reach single element in the array which takes logn time and then we are combining them back in sorted order which takes n time. So overall time complexity is O(nlogn).
#Space complexity is O(n) because we are using extra space to store the left and right arrays during the merge func.