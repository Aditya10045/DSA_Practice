from typing import List

# encode a string array intoa single string using encode and decode it using decode func, here we are using length of string and # as a separator to encode the string array into a single string and then using the same length and # to decode it back into string array.
class Solution: # the solution class whcih will contain all the func

    def encode(self, strs: List[str]) -> str: # encode func takes in a list containing multiple strings , which we have to encode
        res = "" # res is an empty string initialized to store final encoded string.
        for s in strs: # using for loop to traverse each string within strs using s
            res+=str(len(s))+"#"+s # for each string s we are adding its length and # as a separator and then the string itself to res, this way we can decode it back into original string array using the length and # as a separator.
        return res # returning the final encoded string

    def decode(self, s: str) -> List[str]: # decode func which takes in a single encoded string.
        res = [] # res is an empty array initialized to store decoded array of strings.
        i=0 # i pointer to is initialized to zero and it is used to traverse each character of the encoded string s.
        while i < len(s): # while loop to traverse each character till the last.
            j=i # j pointer is initialized to i and it is used to find the length of the string by traversing till # is found.
            while s[j]!="#": # while loop to traverse each character till # is found which means we have reached the end of length of string.
                j+=1 # incrementing j pointer to traverse each character till # is found.
            length=int(s[i:j]) # length of string is found by converting the substring from i to j into integer and storing it in length variable.
            res.append(s[1+j:1+j+length]) # appending the substring from 1+j to 1+j+length to res which is the original string.
            i=1+j+length # updating i pointer to 1+j+length which is the next character after the original string and the loop continues till all strings are decoded.
        return res # returning the final decoded array of strings.

#time complexity of encode func is O(n) because we are traversing each string in the array and adding its length and # as a separator and then the string itself to res, this way we can decode it back into original string array using the length and # as a separator.As for decode func time complexity is O(n) because we are traversing each character of the encoded string s and finding the length of the string by traversing till # is found and then appending the substring from 1+j to 1+j+length to res which is the original string.So total time complexity is O(n) .
#Space complexity overall is O(n) because we are using extra space to store the final encoded string and the decoded array of strings.

sol=Solution()
print(sol.encode(["hello","world"]))
print(sol.decode("5#hello5#world"))