from django.urls import path
from . import views

urlpatterns = [
    path("dashboard/", views.dashboard, name="dashboard"),

    # ==========================
    # CUSTOMER URLs
    # ==========================
    path("customers/", views.customer_list, name="customer_list"),
    path("customers/add/", views.customer_create, name="customer_create"),
    path("customers/<int:pk>/edit/", views.customer_update, name="customer_update"),
    path("customers/<int:pk>/delete/", views.customer_delete, name="customer_delete"),

    # ==========================
    # SUPPLIER URLs
    # ==========================
    path("suppliers/", views.supplier_list, name="supplier_list"),
    path("suppliers/add/", views.supplier_create, name="supplier_create"),
    path("suppliers/<int:pk>/edit/", views.supplier_update, name="supplier_update"),
    path("suppliers/<int:pk>/delete/", views.supplier_delete, name="supplier_delete"),

    # ==========================
    # CATEGORY URLs
    # ==========================
    path("categories/", views.category_list, name="category_list"),
    path("categories/history/", views.category_history, name="category_history"),
    path("categories/add/", views.category_create, name="category_create"),
    path("categories/<int:pk>/edit/", views.category_update, name="category_update"),
    path("categories/<int:pk>/delete/", views.category_delete, name="category_delete"),
    path("categories/<int:pk>/restore/", views.category_restore, name="category_restore"),

    # ==========================
    # PRODUCT URLs
    # ==========================
    path("products/", views.product_list, name="product_list"),
    path("products/history/", views.product_history, name="product_history"),
    path("products/add/", views.product_create, name="product_create"),
    path("products/<int:pk>/edit/", views.product_update, name="product_update"),
    path("products/<int:pk>/delete/", views.product_delete, name="product_delete"),
    path("products/<int:pk>/restore/", views.product_restore, name="product_restore"),

    # ==========================
    # ORDER URLs
    # ==========================
    path("orders/", views.order_list, name="order_list"),
    path("orders/add/", views.order_create, name="order_create"),
    path("orders/<int:pk>/edit/", views.order_update, name="order_update"),
    path("orders/<int:pk>/delete/", views.order_delete, name="order_delete"),

    # Order Items
    path("order_item/<int:order_id>/", views.orderitem_list, name="orderitem_list"),
    path("orderitem_create/<int:order_id>/", views.orderitem_create, name="orderitem_create"),
    path("orderitems/<int:pk>/edit/", views.orderitem_update, name="orderitem_update"),
    path("orderitems/<int:pk>/delete/", views.orderitem_delete, name="orderitem_delete"),

    # ==========================
    # INVOICE URLs
    # ==========================
    path("invoices/", views.invoice_list, name="invoice_list"),
    path("invoices/add/", views.invoice_create, name="invoice_create"),
    path("invoices/order/<int:order_id>/add/", views.invoice_create_from_order, name="invoice_create_from_order"),
    path("invoices/<int:pk>/edit/", views.invoice_update, name="invoice_update"),
    path("invoices/<int:pk>/delete/", views.invoice_delete, name="invoice_delete"),

    # ==========================
    # PAYMENTS URLs
    # ==========================
    path("payments/", views.payment_list, name="payment_list"),
    path("payments/add/", views.payment_create, name="payment_create"),
    path("payments/invoice/<int:invoice_id>/add/", views.payment_create_for_invoice, name="payment_create_for_invoice"),
    path("payments/<int:pk>/edit/", views.payment_update, name="payment_update"),
    path("payments/<int:pk>/delete/", views.payment_delete, name="payment_delete"),

    # ==========================
    # EXPENSE URLs
    # ==========================
    path("expenses/", views.expense_list, name="expense_list"),
    path("expenses/add/", views.expense_create, name="expense_create"),
    path("expenses/<int:pk>/edit/", views.expense_update, name="expense_update"),
    path("expenses/<int:pk>/delete/", views.expense_delete, name="expense_delete"),

    # ==========================
    # STOCK HISTORY URLs
    # ==========================
    path("stockhistory/", views.stockhistory_list, name="stockhistory_list"),
    path("stockhistory/add/", views.stockhistory_create, name="stockhistory_create"),
    path("stockhistory/<int:pk>/edit/", views.stockhistory_update, name="stockhistory_update"),
    path("stockhistory/<int:pk>/delete/", views.stockhistory_delete, name="stockhistory_delete"),
]
