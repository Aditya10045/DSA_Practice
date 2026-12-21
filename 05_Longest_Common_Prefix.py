strs=["flower","flow","flight"] # to find longest common prefix from given strings in list,it should only be considered from the left side and you should see how mnay letters in same order from th elft in all words are identical.

def longestCommonPrefix(strs):
    res=""# initializing empty string to store the longest common prefix and returning as is if does not exist.
    for i in range(len(strs[0])):#for loop running from 0 to length of first string in the list, because we are comparing all strings with first.
        for s in strs: # for loop to access each string in the list whole.
            if i==len(s) or s[i]!=strs[0][i]: # checking if i from above for loop is the last element of s which means till now no common prefix and also checking if current string by s matches string characters of strs first element, if both are true then simply res is returned, because no common prefix exists.
                return res
        res+=strs[0][i]# adding common characters to res
    return res
print(longestCommonPrefix(strs))
#Time complexity of this code is O(n*m) where n is the number of strings in the list and m is the length of the first string in the list.
#Space complexity is O(1) because we are using only constant space to store the result.
