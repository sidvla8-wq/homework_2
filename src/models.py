from typing import List, Optional


class Product:
    def __init__(self, name: str, description: str, price: float, quantity: int):
        self.name = name
        self.description = description
        self.price = price
        self.quantity = quantity


class Category:
    # Атрибуты класса, имена совпадают с тем, что в main.py
    category_count = 0
    product_count = 0

    def __init__(
        self, name: str, description: str, products: Optional[List[Product]] = None
    ):
        self.name = name
        self.description = description
        self.products: List[Product] = products if products is not None else []

        # Автоматическое обновление счётчиков
        Category.category_count += 1
        Category.product_count += len(self.products)

# Задания 1 и 2 обновление класса Category
class Category:
    category_count = 0
    product_count = 0

    def __init__(self, name: str, description: str, products: Optional[List['Product']] = None):
        self.name = name
        self.description = description
        self.__products: List['Product'] = products if products is not None else []

        Category.category_count += 1
        Category.product_count += len(self.__products)

    def add_product(self, product: 'Product') -> None:
        """Добавляет товар в категорию и обновляет счётчик товаров."""
        self.__products.append(product)
        Category.product_count += 1

    @property
    def products(self) -> str:
        """Возвращает форматированный список товаров."""
        if not self.__products:
            return "В категории нет товаров"

        result = []
        for product in self.__products:
            result.append(f"{product.name}, {product.price} руб. Остаток: {product.quantity} шт.")
        return "\n".join(result)


# Обновление класса Product (Задания 3 и 4)
class Product:
    def __init__(self, name: str, description: str, price: float, quantity: int):
        self.name = name
        self.description = description
        self.__price = price
        self.quantity = quantity

    @classmethod
    def new_product(cls, product_data: dict, existing_products: Optional[List['Product']] = None) -> 'Product':
        """Создаёт новый продукт из словаря данных. При наличии дубликата обновляет количество и цену."""
        name = product_data['name']
        description = product_data['description']
        price = product_data['price']
        quantity = product_data['quantity']

        # Проверка на дубликат (дополнительное задание)
        if existing_products:
            for existing_product in existing_products:
                if existing_product.name == name:
                    # Обновляем количество
                    existing_product.quantity += quantity
                    # Выбираем максимальную цену
                    if price > existing_product.__price:
                        existing_product.__price = price
                    return existing_product

        return cls(name, description, price, quantity)

    @property
    def price(self) -> float:
        """Геттер для цены."""
        return self.__price

    @price.setter
    def price(self, value: float) -> None:
        """Сеттер для цены с валидацией и подтверждением при понижении."""
        # Проверка на нулевую/отрицательную цену
        if value <= 0:
            print("Цена не должна быть нулевая или отрицательная")
            return

        # Дополнительное задание: подтверждение при понижении цены
        if value < self.__price:
            confirmation = input(f"Цена понижается с {self.__price} до {value}. Подтвердить? (y/n): ")
            if confirmation.lower() != 'y':
                print("Изменение цены отменено")
                return

        self.__price = value
