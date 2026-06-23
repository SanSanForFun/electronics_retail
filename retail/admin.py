from django.contrib import admin
from django.utils.html import format_html
from django.urls import reverse
from django.db.models import QuerySet

from retail.models import Contact, Product, NetworkNode


@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):
    list_display = ('id', 'email', 'country', 'city', 'street', 'home')
    list_filter = ('country',)
    search_fields = ('country', 'city', 'email')


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'model', 'release_date')
    list_filter = ('release_date',)
    search_fields = ('name', 'model')


@admin.action(description='Очистить задолженность перед поставщиком')
def clear_debt(modeladmin, request, queryset: QuerySet):
    """Обнуляет задолженность у выбранных объектов"""
    updated = queryset.update(debt=0.00)
    modeladmin.message_user(
        request,
        f'Задолженность очищена у {updated} объектов.'
    )


@admin.register(NetworkNode)
class NetworkNodeAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'type', 'get_products', 'supplier_link', 'debt', 'created_at')
    list_filter = ('type', 'contact__city',)
    search_fields = ('name', 'type',)
    actions = [clear_debt]
    readonly_fields = ('created_at', 'hierarchy_level')
    filter_horizontal = ('product',)

    def get_products(self, obj):
        """Отображение продуктов через запятую (первые 5)"""
        products = obj.product.all()[:5]
        if products:
            return ", ".join([p.name for p in products])
        return format_html('<span style="color: #999;">—</span>')

    get_products.short_description = 'Продукты'
    get_products.admin_order_field = 'product'

    @admin.display(description='Поставщик', ordering='supplier')
    def supplier_link(self, obj):
        """Ссылка на поставщика"""
        if obj.supplier:
            url = reverse('admin:retail_networknode_change', args=[obj.supplier.id])
            return format_html('<a href="{}">{}</a>', url, obj.supplier.name)
        return format_html('<span style="color: #999;">—</span>')
