from django.contrib import admin
from .models import Order, OrderItem, Product, Category
# Register your models here.
admin.site.register(Product)
admin.site,register(Category)


class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0
    readonly_fields = ('product_name', 'unit_price', 'quantity')


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('order_number', 'full_name', 'status', 'payment_status', 'subtotal', 'created_at')
    list_filter = ('status', 'payment_status', 'created_at')
    search_fields = ('order_number', 'full_name', 'email', 'phone')
    readonly_fields = ('order_number', 'created_at', 'subtotal')
    inlines = (OrderItemInline,)

    def has_add_permission(self, request):
        # Orders are created through checkout so their subtotal and items stay in sync.
        return False
