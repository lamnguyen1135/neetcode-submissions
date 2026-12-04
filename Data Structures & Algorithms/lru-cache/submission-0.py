class Node:
    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.prev = self.next = None

class LRUCache:

    def __init__(self, capacity: int):
        self.cache = {}
        self.capacity = capacity
        
        self.left, self.right = Node(0,0), Node(0,0)

        self.left.next = self.right
        self.right.prev = self.left

    def remove(self, node):
        prev = node.prev
        nxt = node.next

        prev.next = nxt
        nxt.prev = prev

    def insert(self, node):
        temp = self.right.prev
        temp.next = node
        node.prev = temp

        node.next = self.right
        self.right.prev = node
    def get(self, key: int) -> int:
        if key not in self.cache:
            return -1
        v = self.cache[key].value
        self.remove(self.cache[key])
        self.cache[key] = Node(key,v)
        self.insert(self.cache[key])
        return self.cache[key].value
    def put(self, key: int, value: int) -> None:
        if key not in self.cache:
            self.cache[key] = Node(key, value)
            self.insert(self.cache[key])
        else:
            self.remove(self.cache[key])
            self.cache[key] = Node(key,value)
            self.insert(self.cache[key])

        if len(self.cache) > self.capacity:
            temp = self.left.next
            self.remove(temp)
            del self.cache[temp.key]







