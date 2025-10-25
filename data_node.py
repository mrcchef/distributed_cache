class DataNode:
    def __init__(self, id):
        self._id = id
        self._data_store = {}

    def set(self, key, value):
        self._data_store[key] = value

    def get(self, key):
        return self._data_store.get(key, None)

    def delete(self, key):
        if key in self._data_store:
            del self._data_store[key]
            return True
        return False

    def count_keys(self):
        return len(self._data_store)

    def get_keys(self):
        return list(self._data_store.keys())
