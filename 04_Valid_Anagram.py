#Anagram means using same letters, same number of times to form a different word. For example, "anagram" and "nagaram" are anagrams.
s="anagram"#given string anagram
t="nagaram"
def isAnagram(s,t):
    return sorted(s)==sorted(t) # anagrams means same letters same number of times, so if you sort them then both should be identical, hence you are using sorted func and comparing using == and directly returning, because == returns either True or False
print(isAnagram(s,t))
#Time Complexity: O(nlogn) because we are sorting the list containing n elements.
#Space Complexity: O(n) because we are storing n elements in the sorted list.
#Time Complexity: O(n) because we are traversing the strings of length n only once.
#Space Complexity: O(n) because we are storing n elements in the hash maps.

def isAnagramBetter(s,t):# better approach using hash maps which requires less time even though code may be longer
    if len(s)!=len(t): # comparing lenght first becasue same letter same number of times so if they are not equal thats it case closed and no need to see further.
        return False
    CountS,CountT={},{} # creating 2 hash maps to store the count of letters in both strings, because we need to compare them.
    for i in range(len(s)):# for loop and we are using len(s) because we already checked that both strings are of same length so need only check letters now
        CountS[s[i]]=1+CountS.get(s[i],0)# here we are using get func to get the value of each letter and adding 1 count everytime we come accross it, we are required to use get func because if the letter is not present in the hash map then it will return 0 and we are adding 1 to it, so we will get 1 count anyway which is wrong so.  
        CountT[t[i]]=1+CountT.get(t[i],0)
    for c in CountS: # one more for loop to access the letter counts
        if CountS[c]!=CountT.get(c,0): # if the letter count in both strings is not equal then return False, we are using get func again for same reason as above. 
            return False
    return True
print(isAnagramBetter(s,t))
#Time Complexity: O(n) because we are traversing the strings of length n only once.
#Space Complexity: O(n) because we are storing n elements in the hash maps.
