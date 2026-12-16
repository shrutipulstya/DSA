# 707. Design Linked List (Medium)
# https://leetcode.com/problems/design-linked-list/

# Design your implementation of the linked list. You can choose to use a singly or doubly linked list.
# A node in a singly linked list should have two attributes: val and next. val is the value of the current node, and next is a pointer/reference to the next node.
# If you want to use the doubly linked list, you will need one more attribute prev to indicate the previous node in the linked list. Assume all nodes in the linked list are 0-indexed.
#
# Implement the MyLinkedList class:
#
# 	- MyLinkedList() Initializes the MyLinkedList object.
# 	- int get(int index) Get the value of the index^th node in the linked list. If the index is invalid, return -1.
# 	- void addAtHead(int val) Add a node of value val before the first element of the linked list. After the insertion, the new node will be the first node of the linked list.
# 	- void addAtTail(int val) Append a node of value val as the last element of the linked list.
# 	- void addAtIndex(int index, int val) Add a node of value val before the index^th node in the linked list. If index equals the length of the linked list, the node will be appended to the end of the linked list. If index is greater than the length, the node will not be inserted.
# 	- void deleteAtIndex(int index) Delete the index^th node in the linked list, if the index is valid.
#
#
# Example 1:
#
# Input
# ["MyLinkedList", "addAtHead", "addAtTail", "addAtIndex", "get", "deleteAtIndex", "get"]
# [[], [1], [3], [1, 2], [1], [1], [1]]
# Output
# [null, null, null, null, 2, null, 3]
#
# Explanation
# MyLinkedList myLinkedList = new MyLinkedList();
# myLinkedList.addAtHead(1);
# myLinkedList.addAtTail(3);
# myLinkedList.addAtIndex(1, 2);    // linked list becomes 1->2->3
# myLinkedList.get(1);              // return 2
# myLinkedList.deleteAtIndex(1);    // now the linked list is 1->3
# myLinkedList.get(1);              // return 3
#
#
# Constraints:
#
# 	- 0 <= index, val <= 1000
# 	- Please do not use the built-in LinkedList library.
# 	- At most 2000 calls will be made to get, addAtHead, addAtTail, addAtIndex and deleteAtIndex.


# BRUTE FORCE APPROACH (singly linked list, no dummy node)
# straightforward but needs special cases for head everywhere
# addAtTail walks the whole list since we don't keep a tail pointer
# TC: get/addAtIndex/deleteAtIndex/addAtTail O(n), addAtHead O(1), SC: O(n)

class Node:
    def __init__(self, val, next=None):
        self.val = val
        self.next = next


class MyLinkedListBrute:
    def __init__(self):
        self.head = None
        self.size = 0

    def get(self, index):
        if index < 0 or index >= self.size:
            return -1
        cur = self.head
        for _ in range(index):
            cur = cur.next
        return cur.val

    def addAtHead(self, val):
        self.head = Node(val, self.head)
        self.size += 1

    def addAtTail(self, val):
        if not self.head:
            self.head = Node(val)
        else:
            cur = self.head
            while cur.next:
                cur = cur.next
            cur.next = Node(val)
        self.size += 1

    def addAtIndex(self, index, val):
        if index > self.size:
            return
        if index <= 0:
            self.addAtHead(val)
            return
        cur = self.head
        for _ in range(index - 1):
            cur = cur.next
        cur.next = Node(val, cur.next)
        self.size += 1

    def deleteAtIndex(self, index):
        if index < 0 or index >= self.size:
            return
        if index == 0:
            self.head = self.head.next
        else:
            cur = self.head
            for _ in range(index - 1):
                cur = cur.next
            cur.next = cur.next.next
        self.size -= 1


# OPTIMAL APPROACH (doubly linked list with dummy head and tail)
# dummy nodes mean no special cases for empty list / first / last node
# keep size, and walk from whichever end is closer to the index
# addAtHead and addAtTail become O(1)
# TC: get/addAtIndex/deleteAtIndex O(min(index, size - index)),
#     addAtHead/addAtTail O(1), SC: O(n)

class DNode:
    def __init__(self, val=0):
        self.val = val
        self.prev = None
        self.next = None


class MyLinkedList:
    def __init__(self):
        self.head = DNode()
        self.tail = DNode()
        self.head.next = self.tail
        self.tail.prev = self.head
        self.size = 0

    # returns the node at index (index == size gives the dummy tail)
    def _nodeAt(self, index):
        if index < self.size // 2:
            cur = self.head.next
            for _ in range(index):
                cur = cur.next
        else:
            cur = self.tail
            for _ in range(self.size - index):
                cur = cur.prev
        return cur

    # insert a new node with val right before node
    def _insertBefore(self, node, val):
        new = DNode(val)
        new.prev = node.prev
        new.next = node
        node.prev.next = new
        node.prev = new
        self.size += 1

    def get(self, index):
        if index < 0 or index >= self.size:
            return -1
        return self._nodeAt(index).val

    def addAtHead(self, val):
        self._insertBefore(self.head.next, val)

    def addAtTail(self, val):
        self._insertBefore(self.tail, val)

    def addAtIndex(self, index, val):
        if index > self.size:
            return
        self._insertBefore(self._nodeAt(max(index, 0)), val)

    def deleteAtIndex(self, index):
        if index < 0 or index >= self.size:
            return
        node = self._nodeAt(index)
        node.prev.next = node.next
        node.next.prev = node.prev
        self.size -= 1


for cls in (MyLinkedListBrute, MyLinkedList):
    ll = cls()
    ll.addAtHead(1)
    ll.addAtTail(3)
    ll.addAtIndex(1, 2)  # 1 -> 2 -> 3
    print(ll.get(1))  # 2
    ll.deleteAtIndex(1)  # 1 -> 3
    print(ll.get(1))  # 3
