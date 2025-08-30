class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
        self.prev=None
class d_linkedlist:
    def __init__(self):
        self.head=None
        self.tail=None
    def b_insert(self,data):
        newnode=Node(data)
        newnode.next=self.head
        self.head=newnode
        newnode.prev=None
    def e_insert(self,data):
        newnode=Node(data)
        cur = self.head
        while cur.next:
            cur = cur.next
        cur.next=newnode
        newnode.prev=cur
        self.tail=newnode
    def b_deletion(self):
        if self.head is None:
            print("Empty")
            return
        self.head=self.head.next
        self.head.prev=None
    def e_deletion(self):
        if self.head is None:
            print("Empty")
            return
        if self.head.next is None:
            self.head=None
            return
        cur=self.head
        while cur.next.next:
            cur=cur.next
        cur.next=None
        self.tail=cur
        
    def display(self):
        if self.head is None:
            print("Empty")
            return
        cur=self.head
        while cur:
            print(cur.data,end=" ")
            cur=cur.next
    def find_position(self,pos):
        cur=self.head
        for i in range(pos-1):
            if cur.next is None:
                #print("no position found")
                #break
                return -1
            cur=cur.next
        else: return cur
    def insertion_at_position(self,data,pos):
        newnode=Node(data)
        if pos==1:
            self.b_insert(data)
            return
        cur=self.find_position(pos-1)
        if cur==-1:
            print("No position found")
        else:
            # newnode.next=cur.next
            # cur.next=newnode
            # newnode.next.prev=newnode
            # newnode.prev = cur
            newnode.next = cur.next
            if newnode.next:
                newnode.next.prev = newnode
            cur.next = newnode
            newnode.prev = cur
obj=d_linkedlist()
obj.b_insert(5)
obj.b_insert(25)
obj.b_insert(88)
obj.b_insert(98)
obj.e_insert(85)
obj.display()
print(obj.find_position(1))
print(obj.insertion_at_position(15,4))