"""
Prosperity datamodel — mirror of the official submission interface.
Replace with the official datamodel.py when the competition releases it.
"""
from dataclasses import dataclass, field
from typing import Dict, List, Optional
from enum import IntEnum


class TradingState:
    def __init__(
        self,
        timestamp: int,
        listings: dict,
        order_depths: Dict[str, "OrderDepth"],
        own_trades: Dict[str, List["Trade"]],
        market_trades: Dict[str, List["Trade"]],
        position: Dict[str, int],
        observations: "Observation",
        traderData: str = "",
    ):
        self.timestamp = timestamp
        self.listings = listings
        self.order_depths = order_depths
        self.own_trades = own_trades
        self.market_trades = market_trades
        self.position = position
        self.observations = observations
        self.traderData = traderData


@dataclass
class OrderDepth:
    buy_orders: Dict[int, int] = field(default_factory=dict)   # price -> volume
    sell_orders: Dict[int, int] = field(default_factory=dict)  # price -> volume (negative)


@dataclass
class Order:
    symbol: str
    price: int
    quantity: int  # positive = buy, negative = sell

    def __repr__(self) -> str:
        return f"Order({self.symbol}, {'BUY' if self.quantity > 0 else 'SELL'} {abs(self.quantity)} @ {self.price})"


@dataclass
class Trade:
    symbol: str
    price: int
    quantity: int
    buyer: str = ""
    seller: str = ""
    timestamp: int = 0


class Observation:
    def __init__(self, plainValueObservations: dict = None, conversionObservations: dict = None):
        self.plainValueObservations = plainValueObservations or {}
        self.conversionObservations = conversionObservations or {}


@dataclass
class ConversionObservation:
    bidPrice: float
    askPrice: float
    transportFees: float
    exportTariff: float
    importTariff: float
    sunlight: Optional[float] = None
    humidity: Optional[float] = None
