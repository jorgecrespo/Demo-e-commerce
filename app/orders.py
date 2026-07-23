from decimal import Decimal

from .domain import OrderItemRequest, ProductRepository


def _item_total(item: OrderItemRequest, product_price: Decimal) -> Decimal:
    return product_price * item.quantity


def create_order_total(items: list[OrderItemRequest], products: ProductRepository) -> Decimal:
    total = Decimal("0")
    for item in items:
        if item.quantity <= 0:
            raise ValueError("La cantidad debe ser positiva.")
        product = products.get(item.product_id)
        if product is None:
            raise ValueError("Producto inexistente.")
        total += _item_total(item, product.price)
    return total
