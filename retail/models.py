from django.db import models


class Contact(models.Model):
    """Модель контакт"""
    email = models.EmailField(verbose_name='Email')
    country = models.CharField(verbose_name='Страна')
    city = models.CharField(verbose_name='Город')
    street = models.CharField(verbose_name='Улица')
    home = models.CharField(verbose_name='Номер дома')


class Product(models.Model):
    """Модель продукт"""
    name = models.CharField(verbose_name='Название продукта')
    model = models.CharField(verbose_name='Модель')
    release_date = models.DateField(verbose_name='Дата выхода на рынок')


class NetworkNode(models.Model):
    """Модель звено сети"""

    type_choices = [
        ('factory', 'завод'),
        ('retail', 'Розничная сеть'),
        ('entrepreneur', 'Предприниматель')
    ]
    type = models.CharField(choices=type_choices, verbose_name='Тип')
    name = models.CharField(verbose_name='Название')
    contact = models.OneToOneField(Contact, on_delete=models.CASCADE, verbose_name='Контакты')
    product = models.ManyToManyField(Product, verbose_name='Продукт')
    supplier = models.ForeignKey('self', null=True, on_delete=models.SET_NULL, verbose_name='Поставщик')
    debt = models.DecimalField(max_digits=10, decimal_places=2, verbose_name='Задолженность перед поставщиком')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Время создания')

    class Meta:
        verbose_name = 'Звено сети'
        verbose_name_plural = 'Звенья сети'
        ordering = ['created_at']

    def __str__(self):
        return f'{self.type} - {self.name}'

    @property
    def hierarchy_level(self):
        """Вычисление уровня иерархии"""
        if not self.supplier:
            return 0
        return self.supplier.hierarchy_level + 1
