class LRUCache:

    def __init__(self, capacity: int):
        self.cache = {}
        self.cap = capacity
        

    def get(self, key: int) -> int:
        # print(self.cache.items())
        if key in self.cache:
            temp = self.cache[key]
            del self.cache[key]
            self.cache[key] = temp
            return temp
            
        return -1
        

    def put(self, key: int, value: int) -> None:
        if self.cap <= 0 and key not in self.cache:
            for k in self.cache.keys():
                del self.cache[k]
                break
                
        elif key in self.cache:
            del self.cache[key]

        else:
            self.cap -= 1
            
        self.cache[key] = value

        


# Your LRUCache object will be instantiated and called as such:
# obj = LRUCache(capacity)
# param_1 = obj.get(key)
# obj.put(key,value)