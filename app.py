import os
from typing import Any, Dict

import numpy as np
from distributed_cache import DistributedCache
from dotenv import load_dotenv

load_dotenv()

MODE = os.getenv("MODE")

test_data = {}
for i in range(1000000):
    key = f"key_{i}"
    value = np.random.randint(10000)
    test_data[key] = value
    if MODE == "debug":
        print(f"Setting key: {key} with value: {value}")


def add_key_value_pairs(
    distributed_cache: DistributedCache, key_value_pairs: Dict[str, Any]
):
    for key, value in key_value_pairs.items():
        distributed_cache.set(key, value)


def check_key_value_functionality(distributed_cache):
    add_key_value_pairs(distributed_cache, test_data)

    for key, value in test_data.items():
        assert distributed_cache.get(key) == value

    print("Key-value functionality test passed")


def print_data_node_distribution(distributed_cache: DistributedCache):
    node_keys = []
    for data_node_id, data_node in distributed_cache.get_connections().items():
        node_keys.append(data_node.count_keys())
        print(f"Data node {data_node_id} has {data_node.count_keys()} keys")
        if MODE == "debug":
            print(f"Data node {data_node_id} has keys: {data_node.get_keys()}")
    mean = sum(node_keys) / len(node_keys)
    standard_deviation = (
        sum((x - mean) ** 2 for x in node_keys) / len(node_keys)
    ) ** 0.5
    print(f"Standard deviation: {standard_deviation}")


def add_data_nodes(distributed_cache: DistributedCache):
    data_node_ids = []
    for i in range(3):
        node_id = str(np.random.randint(100000000))
        data_node_ids.append(node_id)
    for data_node_id in data_node_ids:
        distributed_cache.add_data_node(data_node_id)

    print(f"Added {len(data_node_ids)} data nodes")
    print(f"Data node ids: {data_node_ids}")
    return distributed_cache


def display_the_impact_virtual_nodes():
    for num_virtual_nodes in [1, 10, 100, 1000]:
        kwargs = {
            "virtual_nodes": num_virtual_nodes,
        }
        distributed_cache = DistributedCache(**kwargs)
        add_data_nodes(distributed_cache)
        add_key_value_pairs(distributed_cache, test_data)
        print(f"Number of virtual nodes per physical node: {num_virtual_nodes}")
        print("--------------------------------")
        print("Data node distribution:")
        print_data_node_distribution(distributed_cache)
        print("--------------------------------")


if __name__ == "__main__":
    print("Starting the application")
    print(f"Mode: {MODE}")

    display_the_impact_virtual_nodes()
