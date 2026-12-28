import heapq

class OrderBook:
    """A limit order book with price-time priority matching."""

    def __init__(self):
        self.next_order_id  = 1
        self.buyer_heap = []
        self.seller_heap = []
        self.open_orders = {}

    def _clean(self,heap):
        while heap and heap[0][1] not in self.open_orders:
            heapq.heappop(heap)

    def add_order(self, side: str, price: int, quantity: int):
        """
        side: "buy" or "sell"

        Match against the opposite side, rest any remainder, and return
        (order_id, trades) where trades is a list of
        (price, quantity, resting_order_id) in the order they happened.
        """
        order_id  = self.next_order_id
        self.next_order_id +=1
        trades = []
        remaining = quantity
        book = self.seller_heap if side == "buy" else self.buyer_heap
        while remaining >0:
            self._clean(book)

            if not book:
                break 

            key, rest_id = book[0]
            rest_price = key if side == "buy" else -key
            if side == "buy" and rest_price > price:
                break 
            if side == "sell" and rest_price < price:
                break

            resting = self.open_orders[rest_id]
            fill = min(remaining, resting[2])
            trades.append((rest_price, fill, rest_id))
            remaining -=fill
            resting[2] -= fill
            if resting[2] == 0:
                heapq.heappop(book)
                del self.open_orders[rest_id]

        if remaining > 0:
            self.open_orders[order_id] = [side,price, remaining]
            if side == "buy":
                heapq.heappush(self.buyer_heap, (-price, order_id))

            else:
                heapq.heappush(self.seller_heap, (price, order_id))
                    
        return order_id, trades

    def cancel_order(self, order_id: int) -> bool:
        """Remove a resting order. True if removed, False if unknown or not resting."""
        if order_id in self.open_orders:
            del self.open_orders[order_id]
            return True

        return False
        

    def get_best_bid(self):
        """Highest resting buy price, or None."""
        self._clean(self.buyer_heap)
        return -self.buyer_heap[0][0] if self.buyer_heap else None

    def get_best_ask(self):
        """Lowest resting sell price, or None."""
        self._clean(self.seller_heap)
        return self.seller_heap[0][0] if self.seller_heap else None
