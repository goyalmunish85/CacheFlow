import threading
from typing import Any, Optional


class Node:
    def __init__(self, key: Any, value: Any):
        self.key = key
        self.value = value
        self.prev: Optional["Node"] = None
        self.next: Optional["Node"] = None


class LRUCache:
    def __init__(self, capacity: int):
        if capacity <= 0:
            raise ValueError("Capacity must be greater than 0")
        self.capacity = capacity
        self.cache = {}
        # dummy head and tail
        self.head = Node(None, None)
        self.tail = Node(None, None)
        self.head.next = self.tail
        self.tail.prev = self.head
        self.lock = threading.Lock()

    def _remove(self, node: Node):
        """Remove an existing node from the doubly linked list."""
        prev_node = node.prev
        next_node = node.next
        if prev_node:
            prev_node.next = next_node
        if next_node:
            next_node.prev = prev_node
        node.prev = None
        node.next = None

    def _add(self, node: Node):
        """Add a new node right after head."""
        next_node = self.head.next
        self.head.next = node
        node.prev = self.head
        node.next = next_node
        if next_node:
            next_node.prev = node

    def get(self, key: Any) -> Any:
        with self.lock:
            if key in self.cache:
                node = self.cache[key]
                self._remove(node)
                self._add(node)
                return node.value
            return -1

    def put(self, key: Any, value: Any) -> None:
        with self.lock:
            if key in self.cache:
                self._remove(self.cache[key])
            node = Node(key, value)
            self._add(node)
            self.cache[key] = node
            if len(self.cache) > self.capacity:
                # remove the least recently used
                lru = self.tail.prev
                self._remove(lru)
                del self.cache[lru.key]

    def size(self):
        with self.lock:
            return len(self.cache)
