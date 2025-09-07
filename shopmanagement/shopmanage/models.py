from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone
from django.core.validators import RegexValidator


# ==========================
# Customer & Supplier Models
# ==========================
class Customer(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True, blank=True, null=True)
    phone = models.CharField(max_length=10,
        validators=[RegexValidator(regex=r'^\d{10}$', message='Contact number must be exactly 10 digits.')])

    address = models.TextField(blank=True, null=True)
    joined_on = models.DateTimeField(default=timezone.now)
    profile_image = models.ImageField(upload_to="customers/", blank=True, null=True)
    is_deleted = models.BooleanField(default=False)
    deleted_at = models.DateTimeField(blank=True, null=True)
    
    def __str__(self):
        return self.name


class Supplier(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True, blank=True, null=True)
    phone = models.CharField(max_length=10,
        validators=[RegexValidator(regex=r'^\d{10}$', message='Contact number must be exactly 10 digits.')])
    address = models.TextField(blank=True, null=True)
    company_name = models.CharField(max_length=150, blank=True, null=True)
    added_on = models.DateTimeField(default=timezone.now)
    logo = models.ImageField(upload_to="suppliers/", blank=True, null=True)
    is_deleted = models.BooleanField(default=False)
    deleted_at = models.DateTimeField(blank=True, null=True)
    
    def __str__(self):
        return f"{self.name} ({self.company_name})" if self.company_name else self.name


# ==========================
# Product & Inventory Models
# ==========================


class SoftDeleteManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset().filter(is_deleted=False)


class Category(models.Model):
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True, null=True)
    image = models.ImageField(upload_to="categories/", blank=True, null=True)
    is_deleted = models.BooleanField(default=False)
    deleted_at = models.DateTimeField(blank=True, null=True)

    objects = SoftDeleteManager()
    all_objects = models.Manager()  # To access all including deleted

    def __str__(self):
        return self.name

    def soft_delete(self):
        self.is_deleted = True
        self.deleted_at = timezone.now()
        self.save()
        # Soft delete related products
        for product in self.products.all():
            product.soft_delete()

    def restore(self):
        self.is_deleted = False
        self.deleted_at = None
        self.save()
        # Restore related products using the default manager to access all objects
        for product in Product.all_objects.filter(category=self, is_deleted=True):
            product.restore()


class Product(models.Model):
    supplier = models.ForeignKey(Supplier, on_delete=models.SET_NULL, null=True, blank=True, related_name="products")
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, blank=True, related_name="products")
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True, null=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)  # Selling price
    cost_price = models.DecimalField(max_digits=10, decimal_places=2, default=0)  # Purchase price
    stock = models.PositiveIntegerField(default=0)
    reorder_level = models.PositiveIntegerField(default=10)
    created_on = models.DateTimeField(default=timezone.now)
    product_image = models.ImageField(upload_to="products/", blank=True, null=True)
    is_deleted = models.BooleanField(default=False)
    deleted_at = models.DateTimeField(blank=True, null=True)

    objects = SoftDeleteManager()
    all_objects = models.Manager()

    def __str__(self):
        return f"{self.name} ({self.stock} in stock)"

    def soft_delete(self):
        self.is_deleted = True
        self.deleted_at = timezone.now()
        self.save()

    def restore(self):
        self.is_deleted = False
        self.deleted_at = None
        self.save()


class StockHistory(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name="stock_history")
    changed_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)
    quantity_changed = models.IntegerField(help_text="+ve for add, -ve for remove")
    note = models.CharField(max_length=255, blank=True, null=True)
    date = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return f"{self.product.name} ({self.quantity_changed}) on {self.date.strftime('%Y-%m-%d')}"


# ==========================
# Orders & Sales Models
# ==========================
class Order(models.Model):
    customer = models.ForeignKey(Customer, on_delete=models.SET_NULL, null=True, blank=True, related_name="orders")
    ordered_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name="orders")
    order_date = models.DateTimeField(default=timezone.now)
    completed = models.BooleanField(default=False)

    def __str__(self):
        return f"Order #{self.id} - {self.customer.name if self.customer else 'Guest'}"

    @property
    def total_amount(self):
        return sum(item.subtotal for item in self.items.all())


class OrderItem(models.Model):
    order = models.ForeignKey(Order, related_name="items", on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.SET_NULL, null=True)
    quantity = models.PositiveIntegerField(default=1)
    price = models.DecimalField(max_digits=10, decimal_places=2)  # snapshot of product price

    def __str__(self):
        return f"{self.product.name} x {self.quantity}"

    @property
    def subtotal(self):
        return self.price * self.quantity


# ==========================
# Invoice & Payments Models
# ==========================
class Invoice(models.Model):
    order = models.OneToOneField(Order, on_delete=models.CASCADE, related_name="invoice")
    issued_date = models.DateTimeField(default=timezone.now)
    total_amount = models.DecimalField(max_digits=10, decimal_places=2)
    paid = models.BooleanField(default=False)
    invoice_file = models.FileField(upload_to="invoices/", blank=True, null=True)

    def __str__(self):
        return f"Invoice #{self.id} for Order {self.order.id}"


class Payment(models.Model):
    invoice = models.ForeignKey(Invoice, on_delete=models.CASCADE, related_name="payments")
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    payment_date = models.DateTimeField(default=timezone.now)
    payment_method = models.CharField(
        max_length=50,
        choices=[
            ('CASH', 'Cash'),
            ('CARD', 'Card'),
            ('UPI', 'UPI'),
            ('BANK_TRANSFER', 'Bank Transfer'),
        ]
    )
    receipt_image = models.ImageField(upload_to="payments/", blank=True, null=True)

    def __str__(self):
        return f"{self.amount} paid for Invoice {self.invoice.id} ({self.payment_method})"


# ==========================
# Expense Tracking
# ==========================
class Expense(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField(blank=True, null=True)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    date = models.DateTimeField(default=timezone.now)
    added_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name="expenses")
    receipt = models.ImageField(upload_to="expenses/", blank=True, null=True)

    def __str__(self):
        return f"{self.title} - {self.amount}"
