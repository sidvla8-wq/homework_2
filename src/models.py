from typing import List, Dict, Any, Optional


class Product:
    def __init__(self, name: str, description: str, price: float, quantity: int):
        self.name = name
        self.description = description
        self.__price = price  # Приватный атрибут
        self.quantity = quantity

    @classmethod
    def new_product(
        cls, product_data: dict, existing_products: Optional[List["Product"]] = None
    ) -> "Product":
        """Создаёт продукт или обновляет существующий (доп. задание)."""
        name = product_data["name"]
        description = product_data["description"]
        price = product_data["price"]
        quantity = product_data["quantity"]

        if existing_products:
            for existing_product in existing_products:
                if existing_product.name == name:
                    existing_product.quantity += quantity
                    if price > existing_product.__price:
                        existing_product.__price = price
                    return existing_product

        return cls(name, description, price, quantity)

    @property
    def price(self) -> float:
        return self.__price

    @price.setter
    def price(self, value: float) -> None:
        if value <= 0:
            print("Цена не должна быть нулевая или отрицательная")
            return

        if value < self.__price:
            confirmation = input(
                f"Цена понижается с {self.__price} до {value}. Подтвердить? (y/n): "
            )
            if confirmation.lower() != "y":
                print("Изменение цены отменено")
                return

        self.__price = value


class Category:
    category_count = 0
    product_count = 0

    def __init__(
        self, name: str, description: str, products: Optional[List[Product]] = None
    ):
        self.name = name
        self.description = description
        # Приватный список товаров
        self.__products: List[Product] = products if products is not None else []

        Category.category_count += 1
        Category.product_count += len(self.__products)

    def add_product(self, product: Product) -> None:
        """Добавляет товар в категорию."""
        self.__products.append(product)
        Category.product_count += 1

    @property
    def products(self) -> str:
        """Возвращает форматированную строку со списком товаров."""
        if not self.__products:
            return "В категории нет товаров"

        result = []
        for product in self.__products:
            # Форматируем вывод как требуется в задании
            result.append(
                f"{product.name}, {product.price} руб. Остаток: {product.quantity} шт."
            )
        return "\n".join(result)

# задание 15.1
class Product:
    def __init__(self, name: str, description: str, price: float, quantity: int) -> None:
        self.name = name
        self.description = description
        self.price = price
        self.quantity = quantity

    def __str__(self) -> str:
        return f"{self.name}, {self.price} руб. Остаток: {self.quantity} шт."

    def __add__(self, other: "Product") -> float:
        if not isinstance(other, Product):
            return NotImplemented
        return (self.price * self.quantity) + (other.price * other.quantity)

    @classmethod
    def new_product(
        cls,
        data: Dict[str, Any] | None = None,
        name: str | None = None,
        description: str | None = None,
        price: float | None = None,
        quantity: int | None = None
    ) -> "Product":
        """
        Фабричный метод: умеет создавать продукт и из словаря, и из отдельных аргументов.
        Это нужно, чтобы работать с тем вызовом, который есть в main.py.
        """
        if data is not None:
            # Вызов из main.py: Product.new_product({"name": ..., "description": ..., ...})
            return cls(
                name=data["name"],
                description=data["description"],
                price=data["price"],
                quantity=data["quantity"],
            )
        # Обычный вызов: Product.new_product("Name", "Desc", 100.0, 5)
        return cls(name, description, price, quantity)


class Category:
    category_count = 0
    product_count = 0

    def __init__(self, name: str, description: str, products: List[Product]) -> None:
        self.name = name
        self.description = description
        self.products = products

        Category.category_count += 1
        Category.product_count += len(products)

    def _total_quantity(self) -> int:
        return sum(p.quantity for p in self.products)

    def __str__(self) -> str:
        total_qty = self._total_quantity()
        return f"{self.name}, количество продуктов: {total_qty} шт."

    def add_product(self, product: Product) -> None:
        self.products.append(product)
        Category.product_count += 1

# Доп задание 15.1
class CategoryIterator:
    def __init__(self, category: Category) -> None:
        self._products = category.products
        self._index = 0

    def __iter__(self):
        return self

    def __next__(self) -> Product:
        if self._index >= len(self._products):
            raise StopIteration
        product = self._products[self._index]
        self._index += 1
        return product