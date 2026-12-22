from collections import deque

class RecentCounter:

    def __init__(self):
        self.pingTimes = deque()

    def ping(self, t: int) -> int:
        if not self.pingTimes or self.pingTimes[0] >= (t-3000):
            self.pingTimes.append(t)
        else:
            while self.pingTimes and self.pingTimes[0] < (t-3000):
                self.pingTimes.popleft()
            self.pingTimes.append(t)
        
        return len(self.pingTimes)

if __name__ == "__main__":
    # python3 NumberOfRecentCalls.py
    
    obj = RecentCounter()
    ping1 = obj.ping(1)
    print(ping1)
    ping2 = obj.ping(100)
    print(ping2)
    ping3 = obj.ping(3001)
    print(ping3)
    ping4 = obj.ping(3002)
    print(ping4)

