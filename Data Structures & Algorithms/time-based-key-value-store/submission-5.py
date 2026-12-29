class TimeMap:

    def __init__(self):
        self.users = {}
        
    def set(self, key: str, value: str, timestamp: int) -> None:
        if key in self.users:
            self.users[key].append((timestamp, value))
        else:
            self.users[key] = [(timestamp, value)]

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.users:
            return ""
        timeList = self.users[key]

        if timestamp < timeList[0][0]:
            return ""

        l, r = 0, len(timeList) - 1
        mid = 0
        while l <= r:
            mid = l + (r - l) // 2

            if timestamp == timeList[mid][0]:
                return timeList[mid][1]
            elif timeList[mid][0] < timestamp:
                l = mid + 1
            else:
                r = mid - 1

        return timeList[r][1]
        
