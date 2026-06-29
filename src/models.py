from typing import Any, Dict, List, Optional

#  old version
# class Product:
#     def __init__(self, name: str, description: str, price: float, quantity: int):
#         self.name = name
#         self.description = description
#         self.__price = price  # Приватный атрибут
#         self.quantity = quantity
#
#     @classmethod
#     def new_product(
#         cls, product_data: dict, existing_products: Optional[List["Product"]] = None
#     ) -> "Product":
#         """Создаёт продукт или обновляет существующий (доп. задание)."""
#         name = product_data["name"]
#         description = product_data["description"]
#         price = product_data["price"]
#         quantity = product_data["quantity"]
#
#         if existing_products:
#             for existing_product in existing_products:
#                 if existing_product.name == name:
#                     existing_product.quantity += quantity
#                     if price > existing_product.__price:
#                         existing_product.__price = price
#                     return existing_product
#
#         return cls(name, description, price, quantity)
#
#     @property
#     def price(self) -> float:
#         return self.__price
#
#     @price.setter
#     def price(self, value: float) -> None:
#         if value <= 0:
#             print("Цена не должна быть нулевая или отрицательная")
#             return
#
#         if value < self.__price:
#             confirmation = input(
#                 f"Цена понижается с {self.__price} до {value}. Подтвердить? (y/n): "
#             )
#             if confirmation.lower() != "y":
#                 print("Изменение цены отменено")
#                 return
#
#         self.__price = value
#
#
# class Category:
#     category_count = 0
#     product_count = 0
#
#     def __init__(
#         self, name: str, description: str, products: Optional[List[Product]] = None
#     ):
#         self.name = name
#         self.description = description
#         # Приватный список товаров
#         self.__products: List[Product] = products if products is not None else []
#
#         Category.category_count += 1
#         Category.product_count += len(self.__products)
#
#     def add_product(self, product: Product) -> None:
#         """Добавляет товар в категорию."""
#         self.__products.append(product)
#         Category.product_count += 1
#
#     @property
#     def products(self) -> str:
#         """Возвращает форматированную строку со списком товаров."""
#         if not self.__products:
#             return "В категории нет товаров"
#
#         result = []
#         for product in self.__products:
#             # Форматируем вывод как требуется в задании
#             result.append(
#                 f"{product.name}, {product.price} руб. Остаток: {product.quantity} шт."
#             )
#         return "\n".join(result)
#


# задание 15.1
# class Product:
#     def __init__(
#         self, name: str, description: str, price: float, quantity: int
#     ) -> None:
#         self.name = name
#         self.description = description
#         self.price = price
#         self.quantity = quantity
#
#     def __str__(self) -> str:
#         return f"{self.name}, {self.price} руб. Остаток: {self.quantity} шт."
#
#     def __add__(self, other: "Product") -> float:
#         if not isinstance(other, Product):
#             return NotImplemented
#         return (self.price * self.quantity) + (other.price * other.quantity)
#
#     @classmethod
#     def new_product(
#         cls,
#         data: Dict[str, Any] | None = None,
#         name: str | None = None,
#         description: str | None = None,
#         price: float | None = None,
#         quantity: int | None = None,
#     ) -> "Product":
#         if data is not None:
#             return cls(
#                 name=data["name"],
#                 description=data["description"],
#                 price=data["price"],
#                 quantity=data["quantity"],
#             )
#         return cls(name, description, price, quantity)
#
#
# class Category:
#     category_count = 0
#     product_count = 0
#
#     def __init__(self, name: str, description: str, products: List[Product]) -> None:
#         self.name = name
#         self.description = description
#         self.products = products
#
#         Category.category_count += 1
#         Category.product_count += len(products)
#
#     def _total_quantity(self) -> int:
#         return sum(p.quantity for p in self.products)
#
#     def __str__(self) -> str:
#         total_qty = self._total_quantity()
#         return f"{self.name}, количество продуктов: {total_qty} шт."
#
#     def add_product(self, product: Product) -> None:
#         self.products.append(product)
#         Category.product_count += 1
#
#
# # Доп задание 15.1
# class CategoryIterator:
#     def __init__(self, category: Category) -> None:
#         self._products = category.products
#         self._index = 0
#
#     def __iter__(self):
#         return self
#
#     def __next__(self) -> Product:
#         if self._index >= len(self._products):
#             raise StopIteration
#         product = self._products[self._index]
#         self._index += 1
#         return product

# Задание 16.1
class Product:
    def __init__(
            self,
            name: str,
            description: str,
            price: float,
            quantity: int,
    ) -> None:
        self.name = name
        self.description = description
        self.price = price
        self.quantity = quantity

    def __str__(self) -> str:
        return f"{self.name}, {self.price} руб. Остаток: {self.quantity} шт."

    def _total_value(self) -> float:
        """Возвращает общую стоимость товара на складе (цена * количество)."""
        return self.price * self.quantity

    def __add__(self, other: "Product") -> float:
        # Сначала проверяем, что второй объект вообще является продуктом
        if not isinstance(other, Product):
            return NotImplemented

        # Задание 2: Складывать можно только объекты ОДНОГО типа
        if type(self) is not type(other):
            raise TypeError("Нельзя складывать продукты разных типов")

        return self._total_value() + other._total_value()

    @classmethod
    def new_product(
            cls,
            data: Optional[Dict[str, Any]] = None,
            name: Optional[str] = None,
            description: Optional[str] = None,
            price: Optional[float] = None,
            quantity: Optional[int] = None,
    ) -> "Product":
        if data is not None:
            return cls(
                name=data["name"],
                description=data["description"],
                price=data["price"],
                quantity=data["quantity"],
            )
        return cls(name, description, price, quantity)  # type: ignore[arg-type]


class Smartphone(Product):
    """Класс смартфона — наследник Product."""

    def __init__(
            self,
            name: str,
            description: str,
            price: float,
            quantity: int,
            efficiency: float,
            model: str,
            memory: int,
            color: str,
    ) -> None:
        # Вызываем конструктор родителя для общих полей
        super().__init__(name, description, price, quantity)
        # Добавляем специфические поля
        self.efficiency = efficiency
        self.model = model
        self.memory = memory
        self.color = color


class LawnGrass(Product):
    """Класс газонной травы — наследник Product."""

    def __init__(
            self,
            name: str,
            description: str,
            price: float,
            quantity: int,
            country: str,
            germination_period: str,
            color: str,
    ) -> None:
        # Вызываем конструктор родителя
        super().__init__(name, description, price, quantity)
        # Добавляем специфические поля
        self.country = country
        self.germination_period = germination_period
        self.color = color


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

    # Задание 3: Защита метода add_product
    def add_product(self, product: Product) -> None:
        # Проверяем, является ли объект экземпляром Product ИЛИ его наследником
        if not isinstance(product, Product):
            raise TypeError("В категорию можно добавлять только объекты Product или его наследников")

        self.products.append(product)
        Category.product_count += 1