from django.db import models

# 1. МАГАЗИН (Кіоск, точка продажу)
class Shop(models.Model):
    address = models.CharField(max_length=255, verbose_name="Адреса")
    phone = models.CharField(max_length=20, verbose_name="Телефон")
    password = models.CharField(max_length=50, verbose_name="Пароль") # У реальних проєктах використовується вбудований User, але для диплома можна і так

    def __str__(self):
        return self.address
    
# 2. ПРОДУКЦІЯ (каталог)
class Product(models.Model):
    name = models.CharField(max_length=100, verbose_name="Найменування")
    weight = models.FloatField(verbose_name="Вага (кг)")
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Ціна")

    def __str__(self):
        return self.name
    
# 3. ЗАМОВЛЕННЯ  (роблять магазини)
class Order(models.Model):
    STATUS_CHOICES = [
        ('new', 'Нове'),
        ('confirmed', 'Підтверджено'),
        ('delivery', 'В дорозі'),
        ('done', 'Доставлено'),
    ]

    shop = models.ForeignKey(Shop, on_delete=models.CASCADE, verbose_name="Магазин")
    order_date = models.DateTimeField(auto_now_add=True, verbose_name="Дата замовлення")
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='new', verbose_name="Статус")
    
    def __str__(self):
        return f"Замовлення {self.id} - {self.product.name} x {self.quantity} для {self.shop.address}"
    
# 4. СКЛАД ЗАМОВЛЕННЯ (Що саме і скільки купили)
class OrderItem(models.Model):
    order = models.ForeignKey(Order, related_name='items', on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE, verbose_name="Товар")
    quantity = models.PositiveIntegerField(verbose_name="Кількість")

    def __str__(self):
        return f"{self.product.name} ({self.quantity} шт)"