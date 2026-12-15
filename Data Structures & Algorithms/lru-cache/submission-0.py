class LRUCache:

    def __init__(self, capacity: int):
        
        self.capacity = capacity
        self.cache = {}
        
        self.head = Node(0, 0)
        self.tail = Node(0, 0)

        self.head.next = self.tail
        self.tail.prev = self.head
    
    def remove(Self, node):
        prev = node.prev
        next = node.next

        prev.next = next
        next.prev = prev

    def insert(self, node):
        prev = self.tail.prev
        next = self.tail

        node.prev = prev
        node.next = next

        prev.next = node
        next.prev = node

    def get(self, key: int) -> int:
        if key not in self.cache:
            return -1

        node = self.cache[key]
        self.remove(node)
        self.insert(node)

        return node.value
        

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            node = self.cache[key]
            node.value = value
            self.remove(node)
            self.insert(node)

        else:
            node = Node(key, value)

            if len(self.cache) >= self.capacity:
                lru_node = self.head.next
                self.remove(lru_node)
                del self.cache[lru_node.key]

            self.cache[key] = node
            self.insert(node)
        

class Node:
    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.prev = None
        self.next = None