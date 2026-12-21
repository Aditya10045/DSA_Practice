# implement hash set without using in built funcs, set means it will have unique values, hash set means data is entered using hash func, in this case it is key mod lenght of set.hash makes it easier to access elements directly without traversing every element,but multiple elements can be mapped to same index this is called collision, and to prevent that we use chaining or linked list in which we add multiple elements to same index and connect them together using linked list where first element points to address of second element and so on, last element points to none.
class ListNode: # a class to create linked list node to give memory to each element in the hash set.  
    def __init__(self,key): # constructor to initialize set,key and next pointer.
        self.key=key # self points to current object/ set and key is current key so this line means assigning current key in parameter to key in function.
        self.next=None # next is pointer to next element which is empty now so it points to none.
class MyHashSet: # class to create hash set with add, remove and contains and constructor.

    def __init__(self): # constructor to initialize set
        self.set=[ListNode(0) for i in range(10**4)] # creating 10k nodes in the set

        

    def add(self, key: int) -> None: # add func with key as parameter
        cur = self.set[key%len(self.set)]# first key is modded with lenght of hash set to provide index value to store in set and a variable called cur which is current node is pointed to it
        while cur.next: # while cur.next means until a single node is present in the set,this loop will keep running
            if cur.next.key == key: # if key value of the next node is equal to the key value given in the func parameter above
                return # if true then return without anything because no duplicate elements allowed in set.
            cur = cur.next # if not true then cur is pointed to next node and loop continues until either key is found or no more nodes are present in the set.
        cur.next=ListNode(key) # if key is not found then a new node is created with the key value and cur.next points to it which means it is added to the set.

        

    def remove(self, key: int) -> None:# remove func with key to remove particular node
        cur=self.set[key % len(self.set)] #hashing is used to find index of key pf node which needs to be removed.
        while cur.next: # while a node exists it will traverse all nodes in set after cur
            if cur.next.key == key: # if ket of next node is the key to be removed
                cur.next=cur.next.next # then cur.next is pointed to the node after cur.next
                return # which means the current node now starts after the given key element so it is removed
            cur=cur.next # if key is not found then cur is pointed to next node and loop continues until either key is found or no more nodes are present in the set.
        

    def contains(self, key: int) -> bool: # contains func to find whether key exists or not
        cur=self.set[key % len(self.set)] # hashing to find index of key and pointing it to current pointer
        while cur.next: # traverse all nodes after cur until either key is found or no more nodes are present in the set.
            if cur.next.key == key: # if required key is found
                return True# retrun True that yes key exists
            cur=cur.next # update cur from dummy node to node conatining key
        return False # if key not found return false
#time complexity of all three functions is O(n) in worst case because in worst case all elements can be mapped to same index and we have to traverse all of them to find the required key.
#but in average case time it is O(1) because hashing is used to find index of key and we can directly access it without traversing all elements in the set.
#  Space complexity is O(n) because we are storing all elements in the set and each element takes space in memory.

myHashSet = MyHashSet()
print(myHashSet.add(1))
print(myHashSet.contains(1))
print(myHashSet.remove(1))
print(myHashSet.contains(1))


