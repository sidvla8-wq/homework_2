from abc import ABC, abstractmethod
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
# class Product:
#     def __init__(
#         self,
#         name: str,
#         description: str,
#         price: float,
#         quantity: int,
#     ) -> None:
#         self.name = name
#         self.description = description
#         self.price = price
#         self.quantity = quantity
#
#     def __str__(self) -> str:
#         return f"{self.name}, {self.price} руб. Остаток: {self.quantity} шт."
#
#     def _total_value(self) -> float:
#         """Возвращает общую стоимость товара на складе (цена * количество)."""
#         return self.price * self.quantity
#
#     def __add__(self, other: "Product") -> float:
#         # Сначала проверяем, что второй объект вообще является продуктом
#         if not isinstance(other, Product):
#             return NotImplemented
#
#         # Задание 2: Складывать можно только объекты ОДНОГО типа
#         if type(self) is not type(other):
#             raise TypeError("Нельзя складывать продукты разных типов")
#
#         return self._total_value() + other._total_value()
#
#     @classmethod
#     def new_product(
#         cls,
#         data: Optional[Dict[str, Any]] = None,
#         name: Optional[str] = None,
#         description: Optional[str] = None,
#         price: Optional[float] = None,
#         quantity: Optional[int] = None,
#     ) -> "Product":
#         if data is not None:
#             return cls(
#                 name=data["name"],
#                 description=data["description"],
#                 price=data["price"],
#                 quantity=data["quantity"],
#             )
#         return cls(name, description, price, quantity)  # type: ignore[arg-type]
#
#
# class Smartphone(Product):
#     """Класс смартфона — наследник Product."""
#
#     def __init__(
#         self,
#         name: str,
#         description: str,
#         price: float,
#         quantity: int,
#         efficiency: float,
#         model: str,
#         memory: int,
#         color: str,
#     ) -> None:
#         # Вызываем конструктор родителя для общих полей
#         super().__init__(name, description, price, quantity)
#         # Добавляем специфические поля
#         self.efficiency = efficiency
#         self.model = model
#         self.memory = memory
#         self.color = color
#
#
# class LawnGrass(Product):
#     """Класс газонной травы — наследник Product."""
#
#     def __init__(
#         self,
#         name: str,
#         description: str,
#         price: float,
#         quantity: int,
#         country: str,
#         germination_period: str,
#         color: str,
#     ) -> None:
#         # Вызываем конструктор родителя
#         super().__init__(name, description, price, quantity)
#         # Добавляем специфические поля
#         self.country = country
#         self.germination_period = germination_period
#         self.color = color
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
#     # Задание 3: Защита метода add_product
#     def add_product(self, product: Product) -> None:
#         # Проверяем, является ли объект экземпляром Product ИЛИ его наследником
#         if not isinstance(product, Product):
#             raise TypeError(
#                 "В категорию можно добавлять только объекты Product или его наследников"
#             )
#
#         self.products.append(product)
#         Category.product_count += 1

# # Домашнее задание 16.2
#
#
# # Задание 2: Миксин для логирования создания объекта
# class LoggingMixin:
#     """
#     Миксин, который выводит в консоль информацию о создании объекта.
#     ВАЖНО: не передаёт аргументы дальше, чтобы не сломать object.__init__().
#     """
#
#     def __init__(self, *args, **kwargs):
#         # Сначала печатаем информацию о создании
#         args_str = ", ".join(repr(a) for a in args)
#         kwargs_str = ", ".join(f"{k}={v!r}" for k, v in kwargs.items())
#         all_args = ", ".join(filter(None, [args_str, kwargs_str]))
#         print(f"{self.__class__.__name__}({all_args})")
#
#         # ВАЖНО: вызываем super() БЕЗ аргументов.
#         # Дальше по цепочке пойдёт object.__init__(self), что корректно.
#         super().__init__()
#
#
# # Задание 1: Абстрактный базовый класс
# class BaseProduct(ABC, LoggingMixin):
#     """
#     Абстрактный родительский класс для всех продуктов.
#     """
#
#     @abstractmethod
#     def get_category(self) -> str:
#         pass
#
#     @abstractmethod
#     def get_details(self) -> str:
#         pass
#
#
# class Product(BaseProduct):
#     def __init__(
#         self,
#         name: str,
#         description: str,
#         price: float,
#         quantity: int,
#     ) -> None:
#         # Инициализация через миксин. Аргументы миксину нужны только для print.
#         # Миксин сам вызовет super().__init__() без аргументов.
#         super().__init__(name, description, price, quantity)
#
#         self.name = name
#         self.description = description
#         self.price = price
#         self.quantity = quantity
#
#     def __str__(self) -> str:
#         return f"{self.name}, {self.price} руб."
#
#     def _total_value(self) -> float:
#         return self.price * self.quantity
#
#     def __add__(self, other: "Product") -> float:
#         if not isinstance(other, Product):
#             return NotImplemented
#
#         if type(self) is not type(other):
#             raise TypeError("Нельзя складывать продукты разных типов")
#
#         return self._total_value() + other._total_value()
#
#     @classmethod
#     def new_product(
#         cls,
#         data: Optional[Dict[str, Any]] = None,
#         name: Optional[str] = None,
#         description: Optional[str] = None,
#         price: Optional[float] = None,
#         quantity: Optional[int] = None,
#     ) -> "Product":
#         if data is not None:
#             return cls(
#                 name=data["name"],
#                 description=data["description"],
#                 price=data["price"],
#                 quantity=data["quantity"],
#             )
#         return cls(name, description, price, quantity)  # type: ignore[arg-type]
#
#     # Реализация абстрактных методов родителя
#     def get_category(self) -> str:
#         return "Общий продукт"
#
#     def get_details(self) -> str:
#         return f"{self.name}: {self.description}"
#
#
# class Smartphone(Product):
#     def __init__(
#         self,
#         name: str,
#         description: str,
#         price: float,
#         quantity: int,
#         efficiency: float,
#         model: str,
#         memory: int,
#         color: str,
#     ) -> None:
#         super().__init__(name, description, price, quantity)
#         self.efficiency = efficiency
#         self.model = model
#         self.memory = memory
#         self.color = color
#
#     def get_category(self) -> str:
#         return "Смартфон"
#
#     def get_details(self) -> str:
#         return f"{self.name} ({self.model}), {self.memory}GB, {self.color}"
#
#
# class LawnGrass(Product):
#     def __init__(
#         self,
#         name: str,
#         description: str,
#         price: float,
#         quantity: int,
#         country: str,
#         germination_period: str,
#         color: str,
#     ) -> None:
#         super().__init__(name, description, price, quantity)
#         self.country = country
#         self.germination_period = germination_period
#         self.color = color
#
#     def get_category(self) -> str:
#         return "Газонная трава"
#
#     def get_details(self) -> str:
#         return f"{self.name} из {self.country}, прорастает за {self.germination_period}"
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
#         if not isinstance(product, Product):
#             raise TypeError(
#                 "В категорию можно добавлять только объекты Product или его наследников"
#             )
#         self.products.append(product)
#         Category.product_count += 1
#
#
# # Доп задание 16.2 общий абстрактный класс для сущностей с продуктами
# class ContainerWithProducts(ABC):
#     """Абстрактный класс для сущностей, которые содержат список продуктов."""
#
#     @property
#     @abstractmethod
#     def products(self) -> List[Product]:
#         pass
#
#     @abstractmethod
#     def total_cost(self) -> float:
#         pass
#
#
# class Order(ContainerWithProducts, LoggingMixin):
#     """Класс заказа: содержит один товар, количество и итоговую стоимость."""
#
#     def __init__(self, product: Product, quantity: int) -> None:
#         # Для миксина передаём аргументы, но он их использует только для print
#         # и не передаёт дальше.
#         super().__init__()
#         self._product = product
#         self.quantity = quantity
#
#     @property
#     def products(self) -> List[Product]:
#         # В заказе один тип товара, но можно вернуть его как список для интерфейса
#         return [self._product]
#
#     def total_cost(self) -> float:
#         return self._product.price * self.quantity
#
#     def __repr__(self):
#         return f"Order({self._product.name}, qty={self.quantity})"
#
#
# # ЕДИНСТВЕННОЕ определение Category, сразу с наследованием от ContainerWithProducts
# class Category1(ContainerWithProducts):
#     category_count = 0
#     product_count = 0
#
#     def __init__(self, name: str, description: str, products: List[Product]) -> None:
#         # Миксин LoggingMixin сюда не добавляем: Category не должен логироваться
#         # как продукт. Если нужно логировать создание категории — добавь отдельный миксин.
#         self.name = name
#         self.description = description
#         self._internal_products = products
#
#         Category1.category_count += 1
#         Category1.product_count += len(products)
#
#     @property
#     def products(self) -> List[Product]:
#         return self._internal_products
#
#     def total_cost(self) -> float:
#         return sum(p.price * p.quantity for p in self._internal_products)
#
#     def add_product(self, product: Product) -> None:
#         if not isinstance(product, Product):
#             raise TypeError("В категорию можно добавлять только объекты Product или его наследников")
#         self._internal_products.append(product)
#         Category.product_count += 1
#
#     def _total_quantity(self) -> int:
#         return sum(p.quantity for p in self._internal_products)
#
#     def __str__(self) -> str:
#         total_qty = self._total_quantity()
#         return f"{self.name}, количество продуктов: {total_qty} шт."

# Задание 17,1

# --- ЗАДАНИЕ 2 (из прошлого ДЗ): Миксин для логирования ---
class LoggingMixin:
    def __init__(self, *args, **kwargs):
        args_str = ", ".join(repr(a) for a in args)
        kwargs_str = ", ".join(f"{k}={v!r}" for k, v in kwargs.items())
        all_args = ", ".join(filter(None, [args_str, kwargs_str]))
        print(f"{self.__class__.__name__}({all_args})")
        # Важно: не передаем аргументы дальше, чтобы не сломать object.__init__()
        super().__init__()


# --- ЗАДАНИЕ 1 (из прошлого ДЗ): Абстрактный базовый класс ---
class BaseProduct(ABC, LoggingMixin):
    @abstractmethod
    def get_category(self) -> str:
        pass

    @abstractmethod
    def get_details(self) -> str:
        pass


class Product(BaseProduct):
    # Задание 1: Проверка количества при создании
    def __init__(
            self,
            name: str,
            description: str,
            price: float,
            quantity: int,
    ) -> None:
        # Сначала делаем валидацию
        if quantity <= 0:
            raise ValueError("Товар с нулевым количеством не может быть добавлен")

        # Если всё ок, продолжаем инициализацию через миксин
        super().__init__(name, description, price, quantity)

        self.name = name
        self.description = description
        self.price = price
        self.quantity = quantity

    def __str__(self) -> str:
        return f"{self.name}, {self.price} руб."

    def _total_value(self) -> float:
        return self.price * self.quantity

    def __add__(self, other: "Product") -> float:
        if not isinstance(other, Product):
            return NotImplemented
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

    def get_category(self) -> str:
        return "Общий продукт"

    def get_details(self) -> str:
        return f"{self.name}: {self.description}"


class Smartphone(Product):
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
        super().__init__(name, description, price, quantity)
        self.efficiency = efficiency
        self.model = model
        self.memory = memory
        self.color = color

    def get_category(self) -> str:
        return "Смартфон"

    def get_details(self) -> str:
        return f"{self.name} ({self.model}), {self.memory}GB, {self.color}"


class LawnGrass(Product):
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
        super().__init__(name, description, price, quantity)
        self.country = country
        self.germination_period = germination_period
        self.color = color

    def get_category(self) -> str:
        return "Газонная трава"

    def get_details(self) -> str:
        return f"{self.name} из {self.country}, прорастает за {self.germination_period}"


# Абстрактный класс для сущностей с продуктами (из доп. задания прошлого раза)
class ContainerWithProducts(ABC):
    @property
    @abstractmethod
    def products(self) -> List[Product]:
        pass

    @abstractmethod
    def total_cost(self) -> float:
        pass


class Category(ContainerWithProducts):
    category_count = 0
    product_count = 0

    def __init__(self, name: str, description: str, products: List[Product]) -> None:
        self.name = name
        self.description = description
        self._internal_products = products

        Category.category_count += 1
        Category.product_count += len(products)

    @property
    def products(self) -> List[Product]:
        return self._internal_products

    def total_cost(self) -> float:
        return sum(p.price * p.quantity for p in self._internal_products)

    def add_product(self, product: Product) -> None:
        if not isinstance(product, Product):
            raise TypeError("В категорию можно добавлять только объекты Product или его наследников")
        self._internal_products.append(product)
        Category.product_count += 1

    def _total_quantity(self) -> int:
        return sum(p.quantity for p in self._internal_products)

    def __str__(self) -> str:
        total_qty = self._total_quantity()
        return f"{self.name}, количество продуктов: {total_qty} шт."

    # Задание 2: Средний ценник с обработкой ошибки
    def middle_price(self) -> float:
        try:
            total_price = sum(p.price for p in self._internal_products)
            count = len(self._internal_products)
            return total_price / count
        except ZeroDivisionError:
            # Если товаров нет, возвращаем 0, как требовалось в задании
            return 0.0


# Класс Order оставляем для совместимости, если он использовался ранее
class Order(ContainerWithProducts, LoggingMixin):
    def __init__(self, product: Product, quantity: int) -> None:
        super().__init__()
        self._product = product
        self.quantity = quantity

    @property
    def products(self) -> List[Product]:
        return [self._product]

    def total_cost(self) -> float:
        return self._product.price * self.quantity

    def __repr__(self):
        return f"Order({self._product.name}, qty={self.quantity})"

# Дополнительное задание 17,1

class InvalidQuantityError(Exception):
    """Исключение для случаев, когда количество товара недопустимо."""
    pass


# Теперь нужно немного подправить логику в Product и Category, чтобы использовать это исключение.
# Но так как main.py ловит ValueError, нам нужно либо:
# 1. Оставить ValueError в Product (чтобы main.py работал).
# 2. Использовать InvalidQuantityError в Category.add_product.

# Пример адаптации метода add_product в классе Category (замени текущий метод):
"""
    def add_product(self, product: Product) -> None:
        if not isinstance(product, Product):
            raise TypeError("В категорию можно добавлять только объекты Product")

        try:
            if product.quantity <= 0:
                raise InvalidQuantityError("Товар с нулевым или отрицательным количеством не может быть добавлен в категорию")

            self._internal_products.append(product)
            Category.product_count += 1
            print("Товар успешно добавлен в категорию.")

        except InvalidQuantityError as e:
            print(f"Ошибка добавления товара: {e}")
        finally:
            print("Обработка добавления товара завершена.")
"""