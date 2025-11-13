class Node:
    def __init__(self, value):
        '''
        Create new node takes new value 
        '''
        self.value = value
        self.next = None


class LinkedList:
    '''
    Create Linked List
    '''
    def __init__(self, value):
        '''
        Initialize New Linked List \n
        Creates The first Node in the Linked List \n
        Head and Tail should point to this Node 
        '''
        new_node = Node(value) # The first node by default next is none using the Node Class 
        self.head = new_node # Head pointing to this node
        self.tail = new_node # Tail pointing to this node
        self.length = 1 # Length of the Linked List


    def append(self, value):
        '''
        Add New Node to the end of the Linked List \n
        The head should stil pointing to the first Node so no changes \n
        The tail should point to the new node (we add it to the end of the linked list) \n
        The length should increase by 1
        '''
        new_node = Node(value)
        if self.length == 0: #This case if no nodes in the linked list
            self.head = new_node #The headd should point to the new node 
            self.tail = new_node #tail should point to the new node
        else: #This case if the Linked List already has Nodes then the head should not change and point to the first node
            self.tail.next = new_node #The last node in the Linked List should now point to the new node
            self.tail = new_node #The tail now should point to the new node too
        
        self.length += 1 #Increase the length of the Linked List
        return True
    

    def pop(self):
        if self.length == 0: #This case if the linked list is empty returns None
            return None
        
        #If the linked List has nodes (1 or more)
        #Create two pointers to loop over the Nodes so i can get the (n-1) node
        temp = self.head #Will loop to the end of the Linked List
        pre  = self.head  #Will loop to the n-1 node of the Linked List
        while temp.next is not None: # Loop until the temp reaches the last node  
                pre = temp # Pre will point to the same node as temp until temp reaches the last node then pre will point to the n-1 node
                temp = temp.next 
        self.tail = pre #Now pre points to n-1 node (the node should be the new last node) so tail should point to it
        self.tail.next = None #The new last node now should points to None

        if self.length == 0:  #This case if the linked list had only one node (Now Empty Linked List after pop that one node)
            self.head = None #Then the head should be pointing to none
            self.tail = None #Then the tail should be pointing to none 
        
        self.length -= 1 #Decrease The length by 1
        return temp.value
    

    def perpend(self, value):
        '''
        Add Node to the beginng of the Linked List
        '''
        new_node = Node(value)
        if self.length == 0: #The new node should be the first node and only node in the Linked List
            self.head = new_node #The head will point to that node
            self.tail = new_node #The tail should point to it cuz it is the only node in the Linked List
        else: #The linked List has nodes in it so Tail will stay the same no change
            new_node.next = self.head #The new node now point to the same node as head (was the first one)
            self.head = new_node #Now the head should point to the new node 
        self.length += 1 #Increase the length by 1
        return True
    

    def pop_first(self):
        '''
        Remove first item in the Linked List 
        '''
        if self.length == 0: #If the Linked List is empty then it should return None
            return None
        temp = self.head #Temp var to point to the first node to remove it
        self.head = self.head.next  #Head now should point to the second node after we remove the first one (the new first one) will equal to none if the linked list had one node
        temp.next = None  #Temp.next now shouldnt point to any node          
        self.length -= 1 #Decrease the length by 1
        if self.length == 0: #If Linked List had one node then after pop first it should have 0
                self.tail = None #Then tail should point to None
        return temp.value
    

    def get(self, index):
        '''
        Get Value of index in Linked List
        '''
        if index < 0 or index >= self.length: #Check index is valid not negative and note more than the length of the Linked List
            return None
        temp = self.head #Temp is at the start of the Linked List
        for _ in range(index): #Loop to the number form 0 to index will stop on the required index
            temp = temp.next 
        return temp
    

    def set(self, index, value):
        '''
        Set value of index of node
        '''
        temp = self.get(index) #Using get Method to make temp point to the required node in the required index
        if temp:
            temp.value = value #Change value of the node to the required value
            return True
        return False #Return False when the index in invalid
    
    
    def insert(self, index, value):
        '''
        Insert node in specifc index of the linked list
        '''
        if index < 0 or index > self.length: #Check if index is valid not negative and not bigger than length
            return False
        
        if index == 0: #If index is 0 then it should be inserted as the first node == Prepend
            return self.perpend(value) #Return prepend from the linkedlist class
        
        if index == self.length: #If index is equal to the length then it means the node should be iserted at the end of the linked list == Append
            return self.append(value) #Return append from the linkedlist class
        
        new_node = Node(value) 
        temp = self.get(index-1) #Indnex-1 cuz we if we need to insert in index n then node in index n-1 should point to the new node so we get node in index n-1
        new_node.next = temp.next #New node point to the old node in index n (will be in index n+1 after insert)
        temp.next = new_node #Node in index n-1 now point to the new node in index n (The new node)
        self.length += 1 #Increase length by 1
        return True
    

    def remove(self, index):
        '''
        Remove node from specific index in the linked list
        '''
        if index < 0 or index >= self.length: #Check if index is valid not negative and not bigger than length
            return False
        
        if index == 0: #If index is 0 then the first node should be removed = pop_first
            return self.pop_first() #Return pop_first from Linked List class
        
        if index == self.length -1: #If index is equal to length-1 (last node in the linked list) = pop
            return self.pop() #Return pop from Linked List class
        
        prev = self.get(index-1) #If index is n then we should point the node prevoius to it then it should be n-1
        temp = prev.next #And we should point to the node we need to remove in index n
        prev.next = temp.next #Now n-1 index point to n+1 index
        temp.next = None #Now n index points to none it is removed now
        self.length -= 1 #Decrease length by 1
        return True
    

    def reverse(self):
        '''
        Reverse the same list 
        '''
        before = None #Var to point to none the end of the linked list
        temp = self.head #Var to point to head before switching head with tail
        after = temp.next #Var to point to the second node
        self.head = self.tail #Switching head and tail
        self.tail = self.head  #Switching head and tail
        for _ in range(self.length): #loop through the linked list
            after = temp.next #Point to the next node
            temp.next = before #Point to prev node
            before = temp #Point to the current node
            temp = after #Point to the next node
        


    
    def print_list(self):
        '''
        Loop through the linked list and print all values 
        '''
        temp = self.head # Create temp variable points to the first node like the head 
        while temp is not None:
            print(temp.value) # Printing the value of the current node
            temp = temp.next # Temp now points to the next node 



linked_list = LinkedList(1)
print('Head:', linked_list.head.value)   
print('Tail:', linked_list.tail.value)
print('Length:', linked_list.length)
linked_list.append(2) #1,2
linked_list.append(3) #1,2,3
linked_list.perpend(0) #0,1,2,3
linked_list.pop() #0,1,2
linked_list.pop_first() #1,2
linked_list.insert(0,0) #0,1,2
linked_list.remove(2)
print("_______________________________")
linked_list.print_list() #0,1
print("_______________________________")
print("Reversed")
linked_list.reverse()
linked_list.print_list() #1,0


