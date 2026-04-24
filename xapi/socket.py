from .connection import Connection
from .enums import TradeCmd, TradeType, PeriodCode

from typing import List

class Socket(Connection):

    async def login(self, accountId: str, password: str):
        return await self._transaction({
            "command": "login",
            "arguments": {
                "userId": accountId,
                "password": password
            }
        })

    async def logout(self):
        pass

    async def getAllSymbols(self):
        pass

    async def getCalendar(self):
        pass

    async def getChartLastRequest(self, symbol: str, start: int, period: PeriodCode):
        pass

    async def getChartRangeRequest(self, symbol: str, start: int, end: int, period: PeriodCode, ticks: int):
        pass

    async def getCommissionDef(self, symbol: str, volume: float):
        pass

    async def getCurrentUserData(self):
        pass

    async def getIbsHistory(self, start: int, end: int):
        pass

    async def getMarginLevel(self):
        pass

    async def getMarginTrade(self, symbol: str, volume: float):
        pass

    async def getNews(self, start: int, end: int):
        pass

    async def getProfitCalculation(self, symbol: str, cmd: TradeCmd, openPrice: float, closePrice: float, volume: float):
        pass

    async def getServerTime(self):
        pass

    async def getStepRules(self):
        pass

    async def getSymbol(self, symbol: str):
        pass

    async def getTickPrices(self, symbols: List[str], timestamp: int, level: int = 0 ):
        pass

    async def getTradeRecords(self, orders: List[int]):
        pass

    async def getTrades(self, openedOnly: bool = True):
        pass

    async def getTradesHistory(self, start: int, end: int = 0):
        pass

    async def getTradingHours(self, symbols: List[str]):
        pass

    async def getVersion(self):
        pass

    async def ping(self):
        pass

    async def tradeTransaction(self, symbol: str, cmd: TradeCmd, type: TradeType, price: float, volume: float,
                               sl: float = 0, tp: float = 0, order: int = 0, expiration: int = 0,
                               offset: int = 0, customComment: str = str()):
        pass

    async def tradeTransactionStatus(self, order: int):
        pass
