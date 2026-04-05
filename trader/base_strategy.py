"""
Base strategy class — standard interface from playbook section 8.4.

Every product strategy should subclass BaseStrategy and implement:
    estimate_fair_value()
    generate_signal()
    take_orders()
    make_orders()
    risk_overlay()
    log_metrics()
"""
from abc import ABC, abstractmethod
from typing import List, Dict, Optional
from trader.datamodel import Order, OrderDepth, TradingState


class BaseStrategy(ABC):
    def __init__(self, symbol: str, position_limit: int):
        self.symbol = symbol
        self.position_limit = position_limit
        self._fair_value: Optional[float] = None
        self._signal: float = 0.0

    # ------------------------------------------------------------------ #
    #  Core interface — implement in each product strategy
    # ------------------------------------------------------------------ #

    @abstractmethod
    def estimate_fair_value(self, state: TradingState) -> float:
        """Return the estimated fair value for this product."""
        ...

    @abstractmethod
    def generate_signal(self, state: TradingState) -> float:
        """Return a directional signal in [-1, 1]. 0 = neutral."""
        ...

    @abstractmethod
    def take_orders(self, state: TradingState, fair_value: float, signal: float) -> List[Order]:
        """Aggressive orders: cross the spread when price is clearly mis-aligned."""
        ...

    @abstractmethod
    def make_orders(self, state: TradingState, fair_value: float, signal: float) -> List[Order]:
        """Passive orders: place quotes around fair value."""
        ...

    def risk_overlay(self, orders: List[Order], position: int) -> List[Order]:
        """
        Filter or resize orders so that resulting position stays within limits.
        Default implementation clips orders at position_limit; override for
        more sophisticated inventory-aware skewing.
        """
        filtered: List[Order] = []
        projected = position
        for order in orders:
            qty = order.quantity
            # Clip to remaining headroom
            if qty > 0:
                available = self.position_limit - projected
                qty = min(qty, available)
            else:
                available = -self.position_limit - projected
                qty = max(qty, available)
            if qty != 0:
                filtered.append(Order(order.symbol, order.price, qty))
                projected += qty
        return filtered

    def log_metrics(self, state: TradingState, orders: List[Order]) -> Dict:
        """Return a dict of diagnostics to be consumed by the logger."""
        position = state.position.get(self.symbol, 0)
        return {
            "symbol": self.symbol,
            "timestamp": state.timestamp,
            "fair_value": self._fair_value,
            "signal": self._signal,
            "position": position,
            "orders": [(o.price, o.quantity) for o in orders],
        }

    # ------------------------------------------------------------------ #
    #  Entry point called by Trader.run()
    # ------------------------------------------------------------------ #

    def run(self, state: TradingState) -> List[Order]:
        self._fair_value = self.estimate_fair_value(state)
        self._signal = self.generate_signal(state)
        position = state.position.get(self.symbol, 0)

        orders: List[Order] = []
        orders += self.take_orders(state, self._fair_value, self._signal)
        orders += self.make_orders(state, self._fair_value, self._signal)
        orders = self.risk_overlay(orders, position)
        return orders

    # ------------------------------------------------------------------ #
    #  Helpers
    # ------------------------------------------------------------------ #

    @staticmethod
    def best_bid(depth: OrderDepth) -> Optional[int]:
        return max(depth.buy_orders.keys()) if depth.buy_orders else None

    @staticmethod
    def best_ask(depth: OrderDepth) -> Optional[int]:
        return min(depth.sell_orders.keys()) if depth.sell_orders else None

    @staticmethod
    def mid(depth: OrderDepth) -> Optional[float]:
        bb = BaseStrategy.best_bid(depth)
        ba = BaseStrategy.best_ask(depth)
        if bb is not None and ba is not None:
            return (bb + ba) / 2
        return None

    @staticmethod
    def wall_mid(depth: OrderDepth, min_size: int = 5) -> Optional[float]:
        """
        Wall-mid: use the price level with the largest resting size on each side
        instead of the narrow best bid/ask.  Filters out thin top-of-book noise.
        """
        if not depth.buy_orders or not depth.sell_orders:
            return None
        best_bid_wall = max(depth.buy_orders, key=lambda p: depth.buy_orders[p])
        best_ask_wall = min(depth.sell_orders, key=lambda p: abs(depth.sell_orders[p]))
        return (best_bid_wall + best_ask_wall) / 2

    @staticmethod
    def microprice(depth: OrderDepth) -> Optional[float]:
        """Depth-weighted mid: skews toward the side with more liquidity."""
        bb = BaseStrategy.best_bid(depth)
        ba = BaseStrategy.best_ask(depth)
        if bb is None or ba is None:
            return None
        bv = depth.buy_orders[bb]
        av = abs(depth.sell_orders[ba])
        total = bv + av
        if total == 0:
            return (bb + ba) / 2
        return (bb * av + ba * bv) / total
