# ByteBites — Final UML Class Diagram

Refined with the ByteBites Design Agent. All classes, attributes, and methods trace
directly to the client feature request.

```
+---------------------------+
|        Customer           |
+---------------------------+
| - name: str               |
| - order_history: list[Order] |
+---------------------------+
| + __init__(name: str)     |
| + add_order(order: Order) |
| + is_verified() -> bool   |
+---------------------------+
        |
        | places ▼
        |
+---------------------------+         +---------------------------+
|         Order             |         |       MenuItem            |
+---------------------------+         +---------------------------+
| - items: list[MenuItem]   |         | - name: str               |
+---------------------------+         | - price: float            |
| + __init__()              |         | - category: str           |
| + add_item(item: MenuItem)|         | - popularity: int (1-5)   |
| + get_total() -> float    |         +---------------------------+
| + __str__() -> str        |         | + __init__(name, price,   |
+---------------------------+         |   category, popularity)   |
                                      | + __str__() -> str        |
                                      +---------------------------+
                                               |
                                      held by  | ▼
                                               |
                                      +---------------------------+
                                      |          Menu             |
                                      +---------------------------+
                                      | - items: list[MenuItem]   |
                                      +---------------------------+
                                      | + __init__()              |
                                      | + add_item(item: MenuItem)|
                                      | + filter_by_category(     |
                                      |     category: str)        |
                                      |     -> list[MenuItem]     |
                                      | + sort_by_price(          |
                                      |     ascending: bool=True) |
                                      |     -> list[MenuItem]     |
                                      | + sort_by_popularity(     |
                                      |     ascending: bool=False)|
                                      |     -> list[MenuItem]     |
                                      +---------------------------+
```

## Relationships

| From     | To       | Type        | Description                                      |
|----------|----------|-------------|--------------------------------------------------|
| Customer | Order    | Association | A customer places orders; history stored as list  |
| Order    | MenuItem | Aggregation | An order contains references to menu items        |
| Menu     | MenuItem | Composition | The menu owns and manages the collection of items |

## Design Notes

- **Customer.is_verified()** returns `True` if `order_history` has at least one entry.
- **Order.get_total()** sums `item.price` for all items in the order.
- **Menu.filter_by_category()** returns a new list (does not mutate the menu).
- **Menu.sort_by_price()** and **sort_by_popularity()** return sorted copies.
- **popularity** is an integer from 1 (lowest) to 5 (highest).
