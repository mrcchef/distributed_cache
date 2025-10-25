import hashlib
from typing import Set

from sortedcontainers import SortedDict


class ConsistentHash:
    def __init__(self, virtual_nodes: int = 10):
        self.nodes: Set[str] = set()
        self.circular_ring = SortedDict()
        self.virtual_nodes = max(1, virtual_nodes)

    def add_node(self, id):
        # Step 1: Check if node is already in the set
        # Step 2: if present, return
        # Step 3: If not present, calculate the hash of the node and add it to the set
        # Step 4: Add the virtual nodes to the circular ring
        if id in self.nodes:
            return
        self.nodes.add(id)

        for i in range(self.virtual_nodes):
            virtual_node_id = f"{id}#vnode{i}"
            self.circular_ring[self._hash(virtual_node_id)] = id

    def remove_node(self, id):
        if id not in self.nodes:
            return
        self.nodes.remove(id)

        for i in range(self.virtual_nodes):
            virtual_node_id = f"{id}#vnode{i}"
            del self.circular_ring[self._hash(virtual_node_id)]

    def get_node(self, key):
        # Aim: client wants the node where key is present
        # Step 1: Calculate the hash value of key
        # Step 2: Find the next greater node in the circular ring
        # Step 3: Return the node id
        key_hash = self._hash(key)
        idx = self.circular_ring.bisect_left(key_hash)
        if idx == len(self.circular_ring):
            idx = 0

        node_hash = self.circular_ring.keys()[idx]
        return self.circular_ring.get(node_hash)

    def _hash(self, key):
        return int(hashlib.md5(key.encode("utf-8")).hexdigest(), 16)
