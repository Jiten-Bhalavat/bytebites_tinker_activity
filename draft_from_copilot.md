# ByteBites — Draft UML Class Diagram (Copilot Draft)

This is the initial AI-generated UML-style diagram before refinement with the custom agent.

```
+------------------+          +------------------+
|    Customer      |          |    MenuItem       |
+------------------+          +------------------+
| - name: str      |          | - name: str       |
| - order_history: |          | - price: float    |
|   list[Order]    |          | - category: str   |
+------------------+          | - popularity: int  |
| + add_order()    |          +------------------+
| + is_verified(): |          | + __str__()       |
|   bool           |          +------------------+
+------------------+
        |                              |
        | places                       | contains
        v                              v
+------------------+          +------------------+
|     Order        |          |      Menu        |
+------------------+          +------------------+
| - items:         |          | - items:         |
|   list[MenuItem] |          |   list[MenuItem] |
+------------------+          +------------------+
| + add_item()     |          | + add_item()     |
| + total(): float |          | + filter_by_     |
| + __str__()      |          |   category()     |
+------------------+          | + sort_by_price()|
                              | + sort_by_       |
                              |   popularity()   |
                              +------------------+
```

## Observations on This Draft

- The draft includes an `order_history` on Customer that stores `list[Order]`, which aligns with the spec's "past purchase history."
- `is_verified()` checks whether a customer has at least one past order, satisfying the "verify they are real users" requirement.
- MenuItem stores all four required attributes: name, price, category, popularity.
- Menu holds a list of MenuItems and supports filtering by category.
- Order groups items and computes the total cost.
- **Potential issue:** The draft doesn't include a `popularity` attribute with a clear type — should be `int` (1-5 rating) or `float`.
- **Potential issue:** No explicit relationship shown between Customer and Menu (browsing). This is acceptable since browsing is an action, not a stored relationship.
