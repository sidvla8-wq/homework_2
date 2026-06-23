from src.models import Category, Product


def test_product_initialization():
    p = Product(name="Laptop", description="Gaming laptop", price=100000.50, quantity=5)
    assert p.name == "Laptop"
    assert p.description == "Gaming laptop"
    assert p.price == 100000.50
    assert p.quantity == 5


def test_category_initialization():
    p1 = Product("Mouse", "Wireless", 1500.0, 10)
    p2 = Product("Keyboard", "Mechanical", 3000.0, 5)
    cat = Category(
        name="Peripherals", description="Computer accessories", products=[p1, p2]
    )
    assert cat.name == "Peripherals"
    assert len(cat.products) == 2
    assert cat.products[0] is p1


def test_category_counters_increment():
    # Сброс счётчиков перед тестом
    Category.category_count = 0
    Category.product_count = 0

    # Создаём категории, но не сохраняем их в переменные, так как для проверки счётчиков они не нужны
    Category(
        "Phones",
        "Mobile devices",
        [Product("Phone1", "Desc", 50000, 1), Product("Phone2", "Desc", 60000, 1)],
    )

    assert Category.category_count == 1
    assert Category.product_count == 2

    Category("TVs", "Home entertainment", [Product("TV1", "Big screen", 80000, 1)])

    assert Category.category_count == 2
    assert Category.product_count == 3


# Добавляем в tests/test_models.py новые тесты
def test_category_private_products_and_add_product():
    """Проверка приватного атрибута и метода add_product."""
    cat = Category("Test", "Description")
    p = Product("Test Product", "Desc", 100.0, 5)
    cat.add_product(p)
    assert "Test Product, 100.0 руб. Остаток: 5 шт." in cat.products


def test_product_new_product_class_method():
    """Проверка класс‑метода new_product."""
    data = {
        "name": "New Phone",
        "description": "Desc",
        "price": 50000.0,
        "quantity": 10,
    }
    product = Product.new_product(data)
    assert product.name == "New Phone"
    assert product.price == 50000.0


def test_product_price_validation():
    """Проверка валидации цены в сеттере."""
    product = Product("Test", "Desc", 1000.0, 5)

    # Попытка установить отрицательную цену
    product.price = -100
    assert product.price == 1000.0  # Цена не изменилась

    # Установка корректной цены
    product.price = 800.0
    assert product.price == 800.0
