from typing import Dict

from consistent_hash import ConsistentHash
from data_node import DataNode

# This a a distributed cache system
# It uses consistent hashing to distribute the data across the data nodes


class DistributedCache:
    def __init__(self, **kwargs):
        self.consistent_hash = ConsistentHash(kwargs.get("virtual_nodes", 10))
        self.connections: Dict[str, DataNode] = {}

    def get_connections(self):
        return self.connections

    def get(self, key):
        # User wants record corresponding to the key
        # Step 1: Find the data node that stores the key (Consistent Hash will help us find the data node)
        # Step 2: User data node id to get the object/connection of the data node
        # Step 3: Get the record corresponding to the key from the data node
        data_node = self._get_data_node(key)
        return data_node.get(key)

    def set(self, key, value):
        data_node = self._get_data_node(key)
        data_node.set(key, value)

    def delete(self, key):
        data_node = self._get_data_node(key)
        data_node.delete(key)

    def _get_data_node(self, key):
        data_node_id = self.consistent_hash.get_node(key)
        return self.connections.get(data_node_id)

    def add_data_node(self, id):
        # User wants to add a new data node
        # Step 1: Check if data node is already in the connections
        # Step 2: If present, raise an exception
        # Step 3: If not present, create a new data node object and add it to the connections
        # Step 4: Add the data node to the consistent hash
        if id in self.connections:
            raise Exception(f"Data Node {id} already exists in connections")
        data_node = DataNode(id)
        self.connections[id] = data_node
        self.consistent_hash.add_node(id)

    def remove_data_node(self, id):
        # User wants to remove a data node from the connections
        # Step 1: Check if data node is present in the connections
        # Step 2: If not present, raise an exception
        # Step 3: If present, remove the data node from the connections
        # Step 4: Remove the data node from the consistent hash
        if id not in self.connections:
            raise Exception(f"Data Node {id} not found in connections")
        self.connections.pop(id)
        self.consistent_hash.remove_node(id)
