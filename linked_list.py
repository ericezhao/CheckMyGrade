
class Node:
    def __init__(self, data):
        self.data = data # data stored in the node
        self.next = None # reference to the next node


class LinkedList:
    def __init__(self):
        self.head = None # head of the list, initially None
        self.size = 0 # size of the list, initially 0
    
    def append(self, data):
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
        else:
            current = self.head
            while current.next is not None:
                current = current.next
            current.next = new_node
        self.size += 1
    
    def delete(self, key, attribute='email_address'):
        if self.head is None:
            return False
        
        # If head node matches
        if hasattr(self.head.data, attribute) and getattr(self.head.data, attribute) == key:
            self.head = self.head.next
            self.size -= 1
            return True
        
        current = self.head
        while current.next is not None:
            if hasattr(current.next.data, attribute) and getattr(current.next.data, attribute) == key:
                current.next = current.next.next
                self.size -= 1
                return True
            current = current.next
        
        return False
    
    def find(self, key, attribute='email_address'):
        current = self.head
        while current is not None:
            if hasattr(current.data, attribute) and getattr(current.data, attribute) == key:
                return current.data
            current = current.next
        return None
    
    def to_list(self):
        result = []
        current = self.head
        while current is not None:
            result.append(current.data)
            current = current.next
        return result
    
    def clear(self):
        self.head = None
        self.size = 0
    
    def __len__(self):
        return self.size
    
    def __iter__(self):
        current = self.head
        while current is not None:
            yield current.data
            current = current.next

