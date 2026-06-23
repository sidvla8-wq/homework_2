from src.models import Product, Category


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
