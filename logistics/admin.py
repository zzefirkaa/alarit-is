from django.contrib import admin
from .models import Shop, Product, Order, OrderItem

# Це дозволить додавати товари прямо всередині замовлення
class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 1 # Скільки порожніх рядків показувати одразу

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ['id', 'shop', 'order_date', 'status']
    inlines = [OrderItemInline] # Додаємо склад замовлення на сторінку замовлення

admin.site.register(Shop)
admin.site.register(Product)