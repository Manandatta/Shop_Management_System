from django import forms
from django.forms import ModelForm, TextInput, EmailInput, NumberInput, Textarea, Select, FileInput, DateInput,CheckboxInput
from .models import (
    Customer, Supplier, Category, Product, StockHistory,
    Order, OrderItem, Invoice, Payment, Expense
)

# ==========================
# Customer & Supplier Forms
# ==========================
class CustomerForm(ModelForm):
    class Meta:
        model = Customer
        fields = ['name', 'email', 'phone', 'address', 'profile_image']
        widgets = {
            'name': TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter customer name'}),
            'email': EmailInput(attrs={'class': 'form-control', 'placeholder': 'Enter email'}),
            'phone': TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter phone number'}),
            'address': Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Enter address'}),
            'profile_image': FileInput(attrs={'class': 'form-control'}),
        }


class SupplierForm(ModelForm):
    class Meta:
        model = Supplier
        fields = ['name', 'email', 'phone', 'address', 'company_name', 'logo']
        widgets = {
            'name': TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter supplier name'}),
            'email': EmailInput(attrs={'class': 'form-control', 'placeholder': 'Enter email'}),
            'phone': TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter phone number'}),
            'address': Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Enter address'}),
            'company_name': TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter company name'}),
            'logo': FileInput(attrs={'class': 'form-control'}),
        }


# ==========================
# Product & Inventory Forms
# ==========================
class CategoryForm(ModelForm):
    class Meta:
        model = Category
        fields = ['name', 'description', 'image']
        widgets = {
            'name': TextInput(attrs={'class': 'form-control', 'placeholder': 'Category name'}),
            'description': Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Description'}),
            'image': FileInput(attrs={'class': 'form-control'}),
        }


class ProductForm(ModelForm):
    class Meta:
        model = Product
        fields = ['supplier', 'category', 'name', 'description', 'price', 'cost_price', 'stock', 'reorder_level', 'product_image']
        widgets = {
            'supplier': Select(attrs={'class': 'form-control'}),
            'category': Select(attrs={'class': 'form-control'}),
            'name': TextInput(attrs={'class': 'form-control', 'placeholder': 'Product name'}),
            'description': Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Product description'}),
            'price': NumberInput(attrs={'class': 'form-control', 'placeholder': 'Selling price'}),
            'cost_price': NumberInput(attrs={'class': 'form-control', 'placeholder': 'Purchase price'}),
            'stock': NumberInput(attrs={'class': 'form-control', 'placeholder': 'Stock quantity'}),
            'reorder_level': NumberInput(attrs={'class': 'form-control', 'placeholder': 'Reorder level'}),
            'product_image': FileInput(attrs={'class': 'form-control'}),
        }


class StockHistoryForm(ModelForm):
    class Meta:
        model = StockHistory
        fields = ['product', 'quantity_changed', 'note']
        widgets = {
            'product': Select(attrs={'class': 'form-control'}),
            'quantity_changed': NumberInput(attrs={'class': 'form-control', 'placeholder': 'Quantity (+/-)'}),
            'note': TextInput(attrs={'class': 'form-control', 'placeholder': 'Reason for stock change'}),
        }


# ==========================
# Orders & Sales Forms
# ==========================

class OrderForm(ModelForm):
    class Meta:
        model = Order
        fields = ['customer', 'ordered_by', 'completed']

        widgets = {
            'customer': Select(attrs={
                'class': 'form-control',
                'placeholder': 'Select Customer'
            }),
            'ordered_by': Select(attrs={
                'class': 'form-control',
                'placeholder': 'Select Staff/User'
            }),
            'completed': CheckboxInput(attrs={
                'class': 'form-check-input',
            }),
        }

        labels = {
            'customer': 'Customer',
            'ordered_by': 'Ordered By (Staff)',
            'completed': 'Mark as Completed',
        }


class OrderItemForm(ModelForm):
    class Meta:
        model = OrderItem
        fields = ['order', 'product', 'quantity', 'price']
        widgets = {
            'order': Select(attrs={'class': 'form-control'}),
            'product': Select(attrs={'class': 'form-control'}),
            'quantity': NumberInput(attrs={'class': 'form-control', 'placeholder': 'Quantity'}),
            'price': NumberInput(attrs={'class': 'form-control', 'placeholder': 'Price'}),
        }
        labels = {
            'order': 'Order',
            'product': 'Product',
            'quantity': 'Quantity',
            'price': 'Price',
        }


# ==========================
# Invoice & Payment Forms
# ==========================
class InvoiceForm(ModelForm):
    class Meta:
        model = Invoice
        fields = ['order', 'total_amount', 'paid', 'invoice_file']
        widgets = {
            'order': Select(attrs={'class': 'form-control'}),
            'total_amount': NumberInput(attrs={'class': 'form-control', 'placeholder': 'Total amount'}),
            'paid': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
            'invoice_file': FileInput(attrs={'class': 'form-control'}),
        }
        labels = {
            'order': 'Order',
            'total_amount': 'Total Amount',
            'paid': 'Mark as Paid',
            'invoice_file': 'Invoice File',
        }


class PaymentForm(ModelForm):
    class Meta:
        model = Payment
        fields = ['invoice', 'amount', 'payment_date', 'payment_method', 'receipt_image']
        widgets = {
            'invoice': Select(attrs={'class': 'form-control'}),
            'amount': NumberInput(attrs={'class': 'form-control', 'placeholder': 'Payment amount'}),
            'payment_date': DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'payment_method': Select(attrs={'class': 'form-control'}),
            'receipt_image': FileInput(attrs={'class': 'form-control'}),
        }


# ==========================
# Expense Form
# ==========================
class ExpenseForm(ModelForm):
    class Meta:
        model = Expense
        fields = ['title', 'description', 'amount', 'date', 'receipt']
        widgets = {
            'title': TextInput(attrs={'class': 'form-control', 'placeholder': 'Expense title'}),
            'description': Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Description'}),
            'amount': NumberInput(attrs={'class': 'form-control', 'placeholder': 'Expense amount'}),
            'date': DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'receipt': FileInput(attrs={'class': 'form-control'}),
        }
