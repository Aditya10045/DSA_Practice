#group anagrams in list together
from collections import defaultdict

strs=["eat","tea","tan","ate","nat","bat"]#given anangram list
def groupAnagrams(strs):# function to group anagrams takes in only list strs
    res=defaultdict(list)#inititailizing deafult res variable as a default dictionary with list as default value, so that we can append values to it. 
    for s in strs: # using for loop to access each string in the list
        count = [0]*26# creating a count list and adding 26 zeros to represent 26 letters of english alphabet so that each letters count can be added later
        for c in s: # using nested for loop to access first letter of first string in strs list
            count[ord(c)-ord('a')]+=1 # using ord function to find ascii value of current letter and subtracting it from ascii value of "a" to determine its postion in count list, for example if letter is b then its index in count is 1, if its a its zero and so on,and by adding 1 to it we are updating the count of that particular letter while leaving others as zero.
        res[tuple(count)].append(s) # converting count list to tuple because tuple is immutable and its value cannot be changed, so that it can be used as key in res dictionary and appending current string to the list of that key.
    return res.values() # returning only the values of res dictionary which are lists of anagrams grouped together.
print(groupAnagrams(strs))
#Time complexity of this code is O(n*k) where n is the number of strings in the list and k is the maximum length of a string in the list.
#Space complexity is O(n*k) because we are using additional space to store the result in res dictionary which can have at most n keys and each key can have at most k length string in its list.
