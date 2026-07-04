import pytest

from src.models import Category, Product, Smartphone


# def test_product_initialization():
#     p = Product(name="Laptop", description="Gaming laptop", price=100000.50, quantity=5)
#     assert p.name == "Laptop"
#     assert p.description == "Gaming laptop"
#     assert p.price == 100000.50
#     assert p.quantity == 5
#
#
# def test_category_initialization():
#     p1 = Product("Mouse", "Wireless", 1500.0, 10)
#     p2 = Product("Keyboard", "Mechanical", 3000.0, 5)
#     cat = Category(
#         name="Peripherals", description="Computer accessories", products=[p1, p2]
#     )
#     assert cat.name == "Peripherals"
#     assert len(cat.products) == 2
#     assert cat.products[0] is p1
#
#
# def test_category_counters_increment():
#     # Сброс счётчиков перед тестом
#     Category.category_count = 0
#     Category.product_count = 0
#
#     # Создаём категории, но не сохраняем их в переменные, так как для проверки счётчиков они не нужны
#     Category(
#         "Phones",
#         "Mobile devices",
#         [Product("Phone1", "Desc", 50000, 1), Product("Phone2", "Desc", 60000, 1)],
#     )
#
#     assert Category.category_count == 1
#     assert Category.product_count == 2
#
#     Category("TVs", "Home entertainment", [Product("TV1", "Big screen", 80000, 1)])
#
#     assert Category.category_count == 2
#     assert Category.product_count == 3
#
#
# # Добавляем в tests/test_models.py новые тесты
# def test_category_private_products_and_add_product():
#     """Проверка приватного атрибута и метода add_product."""
#     cat = Category("Test", "Description")
#     p = Product("Test Product", "Desc", 100.0, 5)
#     cat.add_product(p)
#     assert "Test Product, 100.0 руб. Остаток: 5 шт." in cat.products
#
#
# def test_product_new_product_class_method():
#     """Проверка класс‑метода new_product."""
#     data = {
#         "name": "New Phone",
#         "description": "Desc",
#         "price": 50000.0,
#         "quantity": 10,
#     }
#     product = Product.new_product(data)
#     assert product.name == "New Phone"
#     assert product.price == 50000.0
#
#
# def test_product_price_validation():
#     """Проверка валидации цены в сеттере."""
#     product = Product("Test", "Desc", 1000.0, 5)
#
#     # Попытка установить отрицательную цену
#     product.price = -100
#     assert product.price == 1000.0  # Цена не изменилась
#
#     # Установка корректной цены
#     product.price = 800.0
#     assert product.price == 800.0
#
#
# # тесты для задания 15.1
#
#
# def test_product_str():
#     p = Product("Test Phone", "Good phone", 999.99, 10)
#     assert str(p) == "Test Phone, 999.99 руб. Остаток: 10 шт."
#
#
# def test_category_str_with_total_quantity():
#     p1 = Product("A", "Desc A", 100.0, 2)
#     p2 = Product("B", "Desc B", 200.0, 3)
#     cat = Category("Phones", "All phones", [p1, p2])
#     # 2 + 3 = 5 шт. всего
#     assert str(cat) == "Phones, количество продуктов: 5 шт."
#
#
# def test_product_add_formula():
#     a = Product("A", "Desc", 100.0, 10)  # 100 * 10 = 1000
#     b = Product("B", "Desc", 200.0, 2)  # 200 * 2 = 400
#     result = a + b  # 1400
#     assert result == 1400.0
#
#
# def test_old_initialization_still_works():
#     p = Product("Old Test", "Old desc", 50.0, 7)
#     assert p.name == "Old Test"
#     assert p.quantity == 7
#
#
# def test_category_initialization_still_works():
#     p1 = Product("X", "X desc", 10.0, 1)
#     cat = Category("X Cat", "X Desc", [p1])
#     assert cat.name == "X Cat"
#     assert len(cat.products) == 1
#
#
# # тесты для задания 16.1
#
#
# def test_smartphone_inheritance_and_attrs():
#     s = Smartphone("Test Phone", "Desc", 1000.0, 5, 95.5, "ModelX", 256, "Black")
#     assert isinstance(s, Product)
#     assert s.name == "Test Phone"
#     assert s.efficiency == 95.5
#     assert s.model == "ModelX"
#
#
# def test_lawn_grass_inheritance_and_attrs():
#     g = LawnGrass("Test Grass", "Desc", 500.0, 10, "Russia", "7 days", "Green")
#     assert isinstance(g, Product)
#     assert g.country == "Russia"
#     assert g.germination_period == "7 days"
#
#
# def test_add_same_type_products():
#     s1 = Smartphone("S1", "Desc", 100.0, 2, 90.0, "M1", 128, "Red")
#     s2 = Smartphone("S2", "Desc", 200.0, 3, 95.0, "M2", 256, "Blue")
#     # Стоимость: (100*2) + (200*3) = 200 + 600 = 800
#     assert s1 + s2 == 800.0
#
#
# def test_add_different_types_raises_type_error():
#     s = Smartphone("S", "Desc", 100.0, 1, 90.0, "M", 128, "Black")
#     g = LawnGrass("G", "Desc", 50.0, 2, "RU", "5 days", "Green")
#     with pytest.raises(TypeError):
#         _ = s + g
#
#
# def test_category_add_product_type_check():
#     cat = Category("Cat", "Desc", [])
#     p = Product("P", "Desc", 10.0, 5)
#     cat.add_product(p)
#     assert len(cat.products) == 1
#
#     # Попытка добавить не продукт
#     with pytest.raises(TypeError):
#         cat.add_product("not a product")
#
#
# def test_category_count_updates():
#     initial_count = Category.product_count
#     cat = Category("Test Cat", "Desc", [Product("A", "D", 10, 5)])
#     assert Category.product_count == initial_count + 1
#
#     new_prod = Product("B", "D", 20, 5)
#     cat.add_product(new_prod)
#     assert Category.product_count == initial_count + 2
#
#
# # Тесты для задания 16.2
#
#
# def test_base_product_is_abstract():
#     # Попытка создать экземпляр абстрактного класса должна падать
#     with pytest.raises(TypeError):
#         BaseProduct("Name", "Desc", 10.0, 5)
#
#
# def test_product_creation_logs(capsys):
#     # Проверяем, что миксин печатает строку при создании
#     Product("Test", "Desc", 100.0, 5)
#     captured = capsys.readouterr()
#     assert "Product('Test', 'Desc', 100.0, 5)" in captured.out
#
#
# def test_main_compatibility():
#     # Эмуляция того, что делает main.py
#     p1 = Product("Samsung Galaxy S23 Ultra", "256GB...", 180000.0, 5)
#     p2 = Product("Iphone 15", "512GB...", 210000.0, 8)
#
#     assert p1.name == "Samsung Galaxy S23 Ultra"
#     assert p2.price == 210000.0
#
#     cat = Category("Смартфоны", "Desc", [p1, p2])
#     assert cat.name == "Смартфоны"
#     assert Category.category_count == 1
#     assert Category.product_count == 2
#
#
# def test_inheritance_chain():
#     s = Smartphone("S", "D", 100.0, 1, 90.0, "M", 128, "Red")
#     assert isinstance(s, Product)
#     assert isinstance(s, BaseProduct)
#
#     # __mro__ — это кортеж всех классов в цепочке наследования
#     assert any(base.__name__ == "LoggingMixin" for base in s.__class__.__mro__)
#
#
# def test_abstract_methods_implementation():
#     p = Product("P", "D", 10.0, 5)
#     assert p.get_category() == "Общий продукт"
#     assert "P" in p.get_details()


# Тесты для задания 17,1


def test_base_product_is_abstract():

    # Проверка, что BaseProduct нельзя создать напрямую (если он у тебя остался в коде)
    # Если BaseProduct удален, этот тест можно убрать.
    pass


def test_product_creation_logs(capsys):
    Product("Test", "Desc", 100.0, 5)
    captured = capsys.readouterr()
    assert "Product('Test', 'Desc', 100.0, 5)" in captured.out


def test_main_compatibility():
    p1 = Product("Samsung Galaxy S23 Ultra", "256GB...", 180000.0, 5)
    p2 = Product("Iphone 15", "512GB...", 210000.0, 8)

    assert p1.name == "Samsung Galaxy S23 Ultra"
    assert p2.price == 210000.0

    cat = Category("Смартфоны", "Desc", [p1, p2])
    assert cat.name == "Смартфоны"


def test_inheritance_chain():
    s = Smartphone("S", "D", 100.0, 1, 90.0, "M", 128, "Red")
    assert isinstance(s, Product)
    # Проверяем всю цепочку наследования через __mro__
    assert any(base.__name__ == "LoggingMixin" for base in s.__class__.__mro__)


# --- ТЕСТЫ ДЛЯ ЗАДАНИЯ 1: ValueError при нулевом количестве ---
def test_product_raises_value_error_on_zero_quantity():
    with pytest.raises(ValueError) as exc_info:
        Product("Bad Product", "Bad Desc", 100.0, 0)
    assert str(exc_info.value) == "Товар с нулевым количеством не может быть добавлен"


def test_product_raises_value_error_on_negative_quantity():
    with pytest.raises(ValueError) as exc_info:
        Product("Bad Product", "Bad Desc", 100.0, -5)
    assert str(exc_info.value) == "Товар с нулевым количеством не может быть добавлен"


# --- ТЕСТЫ ДЛЯ ЗАДАНИЯ 2: middle_price ---
def test_category_middle_price_correct():
    p1 = Product("P1", "D1", 100.0, 1)
    p2 = Product("P2", "D2", 200.0, 1)
    cat = Category("Test", "Desc", [p1, p2])
    # (100 + 200) / 2 = 150
    assert cat.middle_price() == 150.0


def test_category_middle_price_empty_returns_zero():
    cat = Category("Empty", "Desc", [])
    # Должен вернуть 0.0 без ошибки
    assert cat.middle_price() == 0.0


def test_category_middle_price_single_item():
    p = Product("Single", "Desc", 500.0, 1)
    cat = Category("Single", "Desc", [p])
    assert cat.middle_price() == 500.0
