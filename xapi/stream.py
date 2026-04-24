from .connection import Connection


class Stream(Connection):

    def __init__(self):
        super().__init__()
        self.streamSessionId = str()

    async def getBalance(self):
        pass

    async def stopBalance(self):
        pass

    async def getCandles(self, symbol: str):
        pass

    async def stopCandles(self, symbol: str):
        pass

    async def getKeepAlive(self):
        pass

    async def stopKeepAlive(self):
        pass

    async def getNews(self):
        pass

    async def stopNews(self):
        pass

    async def getProfits(self):
        pass

    async def stopProfits(self):
        pass

    async def getTickPrices(self, symbol: str, minArrivalTime: int = 0, maxLevel: int = 2):
        pass

    async def stopTickPrices(self, symbol: str):
        pass

    async def getTrades(self):
        pass

    async def stopTrades(self):
        pass

    async def getTradeStatus(self):
        pass

    async def stopTradeStatus(self):
        pass

    async def ping(self):
        pass
