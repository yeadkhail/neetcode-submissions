class TimeMap:

    def __init__(self):
        self.hashmap = {}

        

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key in self.hashmap:
            self.hashmap[key].append((value,timestamp))
        else:
            self.hashmap[key] = [(value,timestamp)]
        

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.hashmap:
            return ""
        l = 0
        r = len(self.hashmap[key]) - 1
        lis = self.hashmap[key]
        res = ""
        while l <=r :
            mid = (l+r)//2
            if lis[mid][1] <= timestamp:
                res = lis[mid][0]
                l = mid + 1
            else:
                r = mid - 1
        
        return res
                 
        
