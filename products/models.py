from django.db import models

# Create your models here.
from django.db import models

class Category(models.Model):
    name = models.CharField(max_length=200)       # text column, max 200 chars
    slug = models.SlugField(unique=True)           # URL-friendly name e.g. "mens-shoes"
    description = models.TextField(blank=True)     # longer text, optional

    class Meta:
        verbose_name_plural = 'categories'         # fixes "categorys" in admin

    def __str__(self):
        return self.name                           # shows name in admin panel


class Product(models.Model):
    category = models.ForeignKey(                  # links to Category table
        Category, on_delete=models.CASCADE,        # if category deleted, products go too
        related_name='products'
    )
    name = models.CharField(max_length=200)
    slug = models.SlugField(unique=True)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)  # e.g. 1299.99
    stock = models.PositiveIntegerField(default=0)
    image = models.ImageField(upload_to='products/', blank=True, null=True)
    available = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)  # set once on creation
    updated_at = models.DateTimeField(auto_now=True)      # updates every save

    def __str__(self):
        return self.name

    @property
    def in_stock(self):                            # use as product.in_stock, not a column
        return self.stock > 0