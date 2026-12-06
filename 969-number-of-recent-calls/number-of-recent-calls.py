class RecentCounter(object):

    def __init__(self):
        

      def ping(self, t):
        """
        :type t: int
        :rtype: int
        """
        


# Your RecentCounter object will be instantiated and called as such:
# obj = RecentCounter()
# param_1 = obj.ping(t)class RecentCounter(object):

    def __init__(self):
        self.requests = []

    def ping(self, t):
        self.requests.append(t)

        while self.requests[0] < t - 3000:
            self.requests.pop(0)

        return len(self.requests)