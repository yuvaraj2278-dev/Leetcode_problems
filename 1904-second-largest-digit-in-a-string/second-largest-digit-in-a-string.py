class Solution:
    def secondHighest(self, s: str) -> int:
        arr = []
        for i in s:
            if i.isdigit():
                arr.append(i)
        arr = list(dict.fromkeys(arr))   
        arr.sort()
        if len(arr) <= 1:
            return -1
        return int(arr[-2])    

