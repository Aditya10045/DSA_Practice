# implement hash map using no in build funcs, hash map is same as dictionary with key and value pairs but it uses hashing, in this case we mod key by length of hash map and use that as index to insert and to find it.
class ListNode: # class of node to create linked list object, taking a space in memoryand address is assigned
    def __init__(self,key=-1,value=-1,next=None): # constructor for list node class whichb takes self which is current hashmap, key as -1,value as -1 as well initially and next pointer pointing to none initially.
        self.key=key # assiging key in parameter to key in func
        self.value=value# assiging value in parameter to value in func
        self.next=next # # assiging next in parameter to next in func to point to either null or next node in the list.
class MyHashMap: # class of hashmap to implement hashmap objects containing put,get and remove funcs.

    def __init__(self):# constructor to initialize hashmap
        self.map=[ListNode() for i in range(1000)] # creaing 1000  dummy hashmap nodes in the hashmap to store key value pairs in it.and to ensure that even if we remove all elements in the hashmap we still have a dummy node to point to and not lose the address of the hashmap.

    def hash(self,key): # hash func to find index of key in the hashmap by modding key with length of hashmap
        return key % len(self.map) # returing the mod
        

    def put(self, key: int, value: int) -> None: # put func to insert key value pairs into hash maps
        cur = self.map[self.hash(key)] # cur is current node which is pointed to the index of key in the hashmap by using hash func above.
        while cur.next: # while cur.next means until a single node is present in the hashmap.
            if cur.next.key == key: # if key of next node is equal to key of node given to us in the func, then we assign given value to value of the corresponding key in the hashmap.
                cur.next.value = value
                return # return becasue func has achieved its purpose
            cur=cur.next # updating cur pointer to point to the node which matches the key
        cur.next=ListNode(key,value) # if key is not found in the node then a new node is created with key and value and cur.next points to it. 

        

    def get(self, key: int) -> int: # get func to retrieve value of a key in the hashmap
        cur = self.map[self.hash(key)] # cur is current node which is pointed to the index of key in the hashmap by using hash func above.
        while cur.next:# while cur.next means until a single node is present in the hashmap.
            if cur.next.key==key:# if key of next node is equal to key of node given to us in the func.
                return cur.next.value # return the value of the corresponding key in the hashmap.
            cur = cur.next # updating cur pointer to point to the node which matches the key
        return -1 # if key is not found in the node then return -1 which means key does not exist in the hashmap.
        

    def remove(self, key: int) -> None: # remove func to remove key value pair from hashmap
        cur = self.map[self.hash(key)]# cur is current node which is pointed to the index of key in the hashmap by using hash func above.
        while cur.next:# while cur.next means until a single node is present in the hashmap.
            if cur.next.key==key:# if key of next node is equal to key of node given to us in the func.
                cur.next=cur.next.next # remove the node by pointing cur.next to the node after cur.next which means the current node now starts after the given key element so it is removed
                return # return because func has achieved its purpose
            cur = cur.next # updating cur pointer to point to the node which matches the key

#time complexity of all three functions is O(n) in worst case because in worst case all elements can be mapped to same index and we have to traverse all of them to find the required key.But in average case time it is O(1) because hashing is used to find index of key and we can directly access it without traversing all elements in the hashmap.         
# Space complexity is O(n) because we are storing all elements in the hashmap and each element takes space in memory.
myHashMap = MyHashMap()
print(myHashMap.put(1,1))
print(myHashMap.get(1))
print(myHashMap.remove(1))
print(myHashMap.get(1))     
        


