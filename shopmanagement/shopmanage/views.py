from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.db.models import Q, Count, Sum
from django.contrib.auth.decorators import login_required

from .models import (
    Customer, Supplier, Category, Product, StockHistory,
    Order, OrderItem, Invoice, Payment, Expense
)
from .forms import (
    CustomerForm, SupplierForm, CategoryForm, ProductForm,
    StockHistoryForm, OrderForm, OrderItemForm, InvoiceForm,
    PaymentForm, ExpenseForm
)


# ==========================
# DASHBOARD VIEW
# ==========================


@login_required
def dashboard(request):
    """Main dashboard view with quick stats and management links"""
    context = {
        'total_customers': Customer.objects.filter(is_deleted=False).count(),
        'total_products': Product.objects.count(),
        'total_orders': Order.objects.count(),
        'total_suppliers': Supplier.objects.filter(is_deleted=False).count(),
        'recent_orders': Order.objects.order_by('-order_date')[:5],   # ✅ fixed
        'low_stock_products': Product.objects.filter(stock__lt=10)[:5],
    }
    return render(request, "dashboard.html",context)



# ==========================
# CUSTMMER CRU 
# ==========================
@login_required
def customer_list(request):
    query = request.GET.get("q")
    customers = Customer.objects.filter(is_deleted=False)
    if query:
        customers = customers.filter(Q(name__icontains=query) | Q(email__icontains=query) | Q(phone__icontains=query) | Q(address__icontains=query) | Q(joined_on__icontains=query) | Q(profile_image__icontains=query))
    else :
        customers = Customer.objects.filter(is_deleted=False).order_by('-id')
    return render(request, "customer_list.html", {"customers": customers, "query": query})


@login_required
def customer_create(request):
    if request.method == "POST":
        form = CustomerForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, "Customer added successfully!")
            return redirect("customer_list")
        else:
            messages.error(request, "Error adding customer.")
    else:
        form = CustomerForm()
    return render(request, "customer_form.html", {"form": form})


@login_required
def customer_update(request, pk):
    customer = get_object_or_404(Customer, pk=pk)
    if request.method == "POST":
        form = CustomerForm(request.POST, request.FILES, instance=customer)
        if form.is_valid():
            form.save()
            messages.success(request, "Customer updated successfully!")
            return redirect("customer_list")
        else:
            messages.error(request, "Error updating customer.")
    else:
        form = CustomerForm(instance=customer)
    return render(request, "customer_form.html", {"form": form})

@login_required
def customer_delete(request, pk):
    customer = get_object_or_404(Customer, pk=pk, is_deleted=False)

    if request.method == "POST":
        customer.is_deleted = True
        customer.save()
        messages.warning(request, f"Customer '{customer.name}' deleted successfully!")
        return redirect("customer_list")

    # If GET request, render confirmation page
    return render(request, "confirm_delete.html", {"customer": customer})


# ==========================
# SUPPLIER CRUD
# ==========================
@login_required
def supplier_list(request):
    query = request.GET.get("q")
    suppliers = Supplier.objects.filter(is_deleted=False)
    if query:
        suppliers = suppliers.filter(Q(name__icontains=query) | Q(email__icontains=query) | Q(company_name__icontains=query))
    else :
        suppliers = Supplier.objects.filter(is_deleted=False).order_by('-id')
    return render(request, "supplier_list.html", {"suppliers": suppliers, "query": query})


@login_required
def supplier_create(request):
    if request.method == "POST":
        form = SupplierForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, "Supplier added successfully!")
            return redirect("supplier_list")
        else:
            messages.error(request, "Error adding supplier.")
    else:
        form = SupplierForm()
    return render(request, "supplier_form.html", {"form" : form})


@login_required
def supplier_update(request, pk):
    supplier = get_object_or_404(Supplier, pk=pk)
    if request.method == "POST":
        form = SupplierForm(request.POST, request.FILES, instance=supplier)
        if form.is_valid():
            form.save()
            messages.success(request, "Supplier updated successfully!")
            return redirect("supplier_list")
        else:
            messages.error(request, "Error updating supplier.")
    else:
        form = SupplierForm(instance=supplier)
    return render(request, "supplier_form.html", {"form": form})


@login_required
def supplier_delete(request, pk):
    supplier = get_object_or_404(Supplier, pk=pk, is_deleted=False)

    if request.method == "POST":
        supplier.is_deleted = True
        supplier.save()
        messages.warning(request, f"Supplier '{supplier.name}' deleted successfully!")
        return redirect("supplier_list")

    return render(request, "supplier_delete.html", {"supplier": supplier})


# ==========================
# CATEGORY CRUD
# ==========================
@login_required
def category_list(request):
    query = request.GET.get("q")
    categories = Category.objects.all().order_by('-id')
    if query:
        categories = categories.filter(Q(name__icontains=query) | Q(description__icontains=query))
    return render(request, "category_list.html", {"categories": categories, "query": query})


@login_required
def category_history(request):
    """View to show deleted categories"""
    query = request.GET.get("q")
    deleted_categories = Category.all_objects.filter(is_deleted=True).order_by('-deleted_at')
    if query:
        deleted_categories = deleted_categories.filter(Q(name__icontains=query) | Q(description__icontains=query))
    return render(request, "category_history.html", {"categories": deleted_categories, "query": query})


@login_required
def category_create(request):
    if request.method == "POST":
        form = CategoryForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, "Category created successfully!")
            return redirect("category_list")
        else:
            messages.error(request, "Error creating category: " + str(form.errors))  # Display specific form errors
    else:
        form = CategoryForm()
    return render(request, "category_form.html", {"form": form})


@login_required
def category_update(request, pk):
    category = get_object_or_404(Category, pk=pk)
    if request.method == "POST":
        form = CategoryForm(request.POST, request.FILES, instance=category)
        if form.is_valid():
            form.save()
            messages.success(request, "Category updated successfully!")
            return redirect("category_list")
        else:
            messages.error(request, "Error updating category.")
    else:
        form = CategoryForm(instance=category)
    return render(request, "category_form.html", {"form": form})

@login_required
def category_delete(request, pk):
    category = get_object_or_404(Category, pk=pk)
    if request.method == "POST":
        category.soft_delete()
        messages.warning(request, f"Category '{category.name}' moved to trash successfully!")
        return redirect("category_list")
    return render(request, "category_delete.html", {"category": category})


@login_required
def category_restore(request, pk):
    """Restore a deleted category and its products"""
    category = get_object_or_404(Category.all_objects, pk=pk, is_deleted=True)
    if request.method == "POST":
        category.restore()
        messages.success(request, f"Category '{category.name}' and its products restored successfully!")
        return redirect("category_history")
    return render(request, "category_restore.html", {"category": category})


# ==========================
# PRODUCT CRUD
# ==========================
@login_required
def product_list(request):
    query = request.GET.get("q")
    products = Product.objects.all().order_by('-id')
    if query:
        products = products.filter(Q(name__icontains=query) | Q(description__icontains=query))
    return render(request, "product_list.html", {"products": products, "query": query})

@login_required
def product_history(request):
    """View to show deleted products"""
    query = request.GET.get("q")
    deleted_products = Product.all_objects.filter(is_deleted=True).order_by('-deleted_at')
    if query:
        deleted_products = deleted_products.filter(Q(name__icontains=query) | Q(description__icontains=query))
    return render(request, "product_history.html", {"products": deleted_products, "query": query})


@login_required
def product_create(request):
    if request.method == "POST":
        form = ProductForm(request.POST, request.FILES)
        if form.is_valid():
            # Debug: Print form data before saving
            print("Form is valid. Data:", form.cleaned_data)
            product = form.save()
            print("Product saved with ID:", product.id)
            messages.success(request, "Product created successfully!")
            return redirect("product_list")
        else:
            # Debug: Print form errors
            print("Form errors:", form.errors)
            messages.error(request, "Error creating product: " + str(form.errors))  # Display specific form errors
    else:
        form = ProductForm()
    return render(request, "product_form.html", {"form": form})


@login_required
def product_update(request, pk):
    product = get_object_or_404(Product, pk=pk)
    if request.method == "POST":
        form = ProductForm(request.POST, request.FILES, instance=product)
        if form.is_valid():
            form.save()
            messages.success(request, "Product updated successfully!")
            return redirect("product_list")
        else:
            messages.error(request, "Error updating product.")
    else:
        form = ProductForm(instance=product)
    return render(request, "product_form.html", {"form": form})

@login_required
def product_delete(request, pk):
    product = get_object_or_404(Product, pk=pk)
    if request.method == "POST":
        product.soft_delete()
        messages.warning(request, f"Product '{product.name}' moved to trash successfully!")
        return redirect("product_list")
    return render(request, "product_delete.html", {"product": product})

@login_required
def product_restore(request, pk):
    """Restore a deleted product"""
    product = get_object_or_404(Product.all_objects, pk=pk, is_deleted=True)
    if request.method == "POST":
        product.restore()
        messages.success(request, f"Product '{product.name}' restored successfully!")
        return redirect("product_history")
    return render(request, "product_restore.html", {"product": product})


# ==========================
# ORDER CRUD (with items)
# ==========================
@login_required
def order_list(request):
    query = request.GET.get("q")
    orders = Order.objects.all().order_by('-id')
    if query:
        orders = orders.filter(Q(customer__name__icontains=query) | Q(id__icontains=query))
    return render(request, "order_list.html", {"orders": orders, "query": query})


@login_required
def order_create(request):
    if request.method == "POST":
        form = OrderForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Order created successfully!")
            return redirect("order_list")
        else:
            messages.error(request, "Error creating order.")
    else:
        form = OrderForm()
    return render(request, "order_form.html", {"form": form})


@login_required
def order_update(request, pk):
    order = get_object_or_404(Order, pk=pk)
    if request.method == "POST":
        form = OrderForm(request.POST, instance=order)
        if form.is_valid():
            form.save()
            messages.success(request, "Order updated successfully!")
            return redirect("order_list")
        else:
            messages.error(request, "Error updating order.")
    else:
        form = OrderForm(instance=order)
    return render(request, "order_form.html", {"form": form})

@login_required
def order_delete(request, pk):
    order = get_object_or_404(Order, pk=pk)
    if request.method == "POST":
        order.delete()
        messages.warning(request, f"Order #{order.id} deleted successfully!")
        return redirect("order_list")
    return render(request, "order_delete.html", {"order": order})



# ==========================
# EXPENSE CRUD
# ==========================
@login_required
def expense_list(request):
    query = request.GET.get("q")
    expenses = Expense.objects.all().order_by('-id')
    if query:
        expenses = expenses.filter(Q(title__icontains=query) | Q(description__icontains=query))
    return render(request, "expense_list.html", {"expenses": expenses, "query": query})


@login_required
def expense_create(request):
    if request.method == "POST":
        form = ExpenseForm(request.POST, request.FILES)
        if form.is_valid():
            expense = form.save(commit=False)
            expense.added_by = request.user
            expense.save()
            messages.success(request, "Expense added successfully!")
            return redirect("expense_list")
        else:
            messages.error(request, "Error adding expense.")
    else:
        form = ExpenseForm()
    return render(request, "expense_form.html", {"form": form})


@login_required
def expense_update(request, pk):
    expense = get_object_or_404(Expense, pk=pk)
    if request.method == "POST":
        form = ExpenseForm(request.POST, request.FILES, instance=expense)
        if form.is_valid():
            form.save()
            messages.success(request, "Expense updated successfully!")
            return redirect("expense_list")
        else:
            messages.error(request, "Error updating expense.")
    else:
        form = ExpenseForm(instance=expense)
    return render(request, "expense_form.html", {"form": form})


@login_required
def expense_delete(request, pk):
    expense = get_object_or_404(Expense, pk=pk)
    expense.delete()
    messages.warning(request, "Expense deleted successfully!")
    return redirect("expense_list")

# ==========================
# STOCK HISTORY CRUD
# ==========================
from django.db import transaction

@login_required
def stockhistory_list(request):
    q = request.GET.get("q", "")
    logs = StockHistory.objects.select_related("product", "changed_by").order_by("-date")
    if q:
        logs = logs.filter(
            Q(product__name__icontains=q) |
            Q(note__icontains=q) |
            Q(changed_by__username__icontains=q)
        )
    return render(request, "stockhistory_list.html", {"logs": logs, "q": q})


@login_required
def stockhistory_create(request):
    # Typically stock history is created via product/order actions,
    # but providing a manual form is sometimes useful for adjustments.
    if request.method == "POST":
        form = StockHistoryForm(request.POST)
        if form.is_valid():
            with transaction.atomic():
                log = form.save(commit=False)
                log.changed_by = request.user
                log.save()
                # Apply the stock mutation to product
                product = log.product
                product.stock = product.stock + log.quantity_changed
                product.save()
            messages.success(request, "Stock adjustment recorded and applied ✅")
            return redirect("stockhistory_list")
        messages.error(request, "Could not create stock history ❌")
    else:
        form = StockHistoryForm()
    return render(request, "stockhistory_form.html", {"form": form})


@login_required
def stockhistory_update(request, pk):
    # Editing stock history is dangerous because it would require reconciling previous stock.
    # We’ll allow editing note only to keep inventory integrity intact.
    entry = get_object_or_404(StockHistory, pk=pk)
    if request.method == "POST":
        form = StockHistoryForm(request.POST, instance=entry)
        if form.is_valid():
            # Only update note; prevent quantity/product edit via form clean
            entry.note = form.cleaned_data.get("note")
            entry.save(update_fields=["note"])
            messages.success(request, "Stock history note updated ✅")
            return redirect("stockhistory_list")
        messages.error(request, "Could not update stock history ❌")
    else:
        # Render with disabled fields for product/quantity
        form = StockHistoryForm(instance=entry)
        form.fields["product"].disabled = True
        form.fields["quantity_changed"].disabled = True
    return render(request, "stockhistory_form.html", {"form": form, "entry": entry})


@login_required
def stockhistory_delete(request, pk):
    entry = get_object_or_404(StockHistory, pk=pk)
    if request.method == "POST":
        entry.delete()
        messages.warning(request, "Stock history entry deleted (no stock change) 🗑️")
        return redirect("stockhistory_list")
    return render(request, "stockhistory_confirm_delete.html", {"entry": entry})

# ==========================
# ORDER ITEMS (CRUD + stock safety)
# ==========================
@login_required
def orderitem_list(request, order_id):
    order = get_object_or_404(Order, pk=order_id)
    q = request.GET.get("q", "")
    items = order.items.select_related("product").all()
    if q:
        items = items.filter(Q(product__name__icontains=q))
    context = {
        "order": order,
        "items": items,
        "q": q,
        "order_total": order.total_amount,
    }
    return render(request, "orderitem_list.html", context)


@login_required
def orderitem_create(request, order_id):
    order = get_object_or_404(Order, pk=order_id)
    if request.method == "POST":
        form = OrderItemForm(request.POST)
        if form.is_valid():
            with transaction.atomic():
                item = form.save(commit=False)
                item.order = order
                item.save()
                # Adjust stock (reduce)
                if item.product:
                    item.product.stock = item.product.stock - item.quantity
                    item.product.save()
                    StockHistory.objects.create(
                        product=item.product,
                        changed_by=request.user,
                        quantity_changed=-item.quantity,
                        note=f"Sold in Order #{order.id}"
                    )
            messages.success(request, "Item added to order ✅")
            return redirect("orderitem_list", order_id=order.id)
        messages.error(request, "Could not add item ❌")
    else:
        # Pre-select order in form (readonly in template)
        form = OrderItemForm(initial={"order": order})
        form.fields["order"].disabled = True
    return render(request, "orderitem_form.html", {"form": form, "order": order})


@login_required
def orderitem_update(request, pk):
    item = get_object_or_404(OrderItem, pk=pk)
    order = item.order
    old_product_id = item.product_id
    old_qty = item.quantity

    if request.method == "POST":
        form = OrderItemForm(request.POST, instance=item)
        if form.is_valid():
            with transaction.atomic():
                updated_item = form.save(commit=False)

                # If product changed, revert stock for old product and reduce stock for new product
                if updated_item.product_id != old_product_id:
                    # revert old
                    if old_product_id:
                        old_product = Product.objects.get(pk=old_product_id)
                        old_product.stock = old_product.stock + old_qty
                        old_product.save()
                        StockHistory.objects.create(
                            product=old_product,
                            changed_by=request.user,
                            quantity_changed=old_qty,
                            note=f"Order #{order.id}: item product changed (revert old)"
                        )
                    # reduce new
                    if updated_item.product:
                        updated_item.product.stock = updated_item.product.stock - updated_item.quantity
                        updated_item.product.save()
                        StockHistory.objects.create(
                            product=updated_item.product,
                            changed_by=request.user,
                            quantity_changed=-updated_item.quantity,
                            note=f"Order #{order.id}: item product changed (apply new)"
                        )
                else:
                    # Same product, adjust delta quantity if quantity changed
                    delta = updated_item.quantity - old_qty
                    if delta != 0 and updated_item.product:
                        updated_item.product.stock = updated_item.product.stock - delta
                        updated_item.product.save()
                        StockHistory.objects.create(
                            product=updated_item.product,
                            changed_by=request.user,
                            quantity_changed=-delta,
                            note=f"Order #{order.id}: quantity updated (Δ {delta})"
                        )

                updated_item.save()
            messages.success(request, "Order item updated ✅")
            return redirect("orderitem_list", order_id=order.id)
        messages.error(request, "Could not update item ❌")
    else:
        form = OrderItemForm(instance=item)
        form.fields["order"].disabled = True
    return render(request, "orderitem_form.html", {"form": form, "order": order, "item": item})

@login_required
def orderitem_delete(request, pk):
    item = get_object_or_404(OrderItem, pk=pk)
    order_id = item.order_id
    if request.method == "POST":
        with transaction.atomic():
            if item.product:
                item.product.stock = item.product.stock + item.quantity
                item.product.save()
                StockHistory.objects.create(
                    product=item.product,
                    changed_by=request.user,
                    quantity_changed=item.quantity,
                    note=f"Order #{order_id}: item removed (stock restored)"
                )
            item.delete()
        messages.warning(request, "Order item removed and stock restored 🗑️")
        return redirect("orderitem_list", order_id=order_id)
    return render(request, "orderitem_confirm_delete.html", {"item": item})


# ==========================
# INVOICE CRUD
# ==========================
@login_required
def invoice_list(request):
    q = request.GET.get("q", "")
    invoices = Invoice.objects.select_related("order", "order__customer").order_by("-id")
    if q:
        invoices = invoices.filter(
            Q(id__icontains=q) |
            Q(order__id__icontains=q) |
            Q(order__customer__name__icontains=q)
        )
    return render(request, "invoice_list.html", {"invoices": invoices, "q": q})


@login_required
def invoice_create(request):
    """
    Create a new invoice. If linked order is selected,
    we prefill total_amount from the order total (but allow override).
    """
    if request.method == "POST":
        form = InvoiceForm(request.POST, request.FILES)
        if form.is_valid():
            invoice = form.save(commit=False)
            if invoice.order and invoice.total_amount in (None, 0):
                invoice.total_amount = invoice.order.total_amount
            invoice.save()
            messages.success(request, f"Invoice #{invoice.id} created ✅")
            return redirect("invoice_list")
        messages.error(request, "Could not create invoice ❌")

    else:
        # ✅ prefill when opening form
        order_id = request.GET.get("order")  # e.g. /invoices/create/?order=3
        if order_id:
            try:
                from .models import Order
                order = Order.objects.get(id=order_id)
                form = InvoiceForm(initial={
                    "order": order,
                    "total_amount": order.total_amount
                })
            except Order.DoesNotExist:
                form = InvoiceForm()
        else:
            form = InvoiceForm()

    return render(request, "invoice_form.html", {"form": form})


@login_required
def invoice_create_from_order(request, order_id):
    order = get_object_or_404(Order, pk=order_id)
    # If invoice already exists for this order, redirect to update
    existing = getattr(order, "invoice", None)
    if existing:
        messages.info(request, f"Invoice already exists for Order #{order.id}.")
        return redirect("invoice_update", pk=existing.id)

    if request.method == "POST":
        form = InvoiceForm(request.POST, request.FILES, initial={"order": order, "total_amount": order.total_amount})
        if form.is_valid():
            invoice = form.save(commit=False)
            invoice.order = order
            # ensure total_amount defaults to order.total_amount
            if not invoice.total_amount:
                invoice.total_amount = order.total_amount
            invoice.save()
            messages.success(request, f"Invoice #{invoice.id} created for Order #{order.id} ✅")
            return redirect("invoice_list")
        messages.error(request, "Could not create invoice ❌")
    else:
        form = InvoiceForm(initial={"order": order, "total_amount": order.total_amount})
        form.fields["order"].disabled = True
    return render(request, "invoice_form.html", {"form": form, "order": order})


@login_required
def invoice_update(request, pk):
    invoice = get_object_or_404(Invoice, pk=pk)
    if request.method == "POST":
        form = InvoiceForm(request.POST, request.FILES, instance=invoice)
        if form.is_valid():
            inv = form.save()
            messages.success(request, f"Invoice #{inv.id} updated ✅")
            return redirect("invoice_list")
        messages.error(request, "Could not update invoice ❌")
    else:
        form = InvoiceForm(instance=invoice)
    return render(request, "invoice_form.html", {"form": form, "invoice": invoice})


@login_required
def invoice_delete(request, pk):
    invoice = get_object_or_404(Invoice, pk=pk)
    invoice.delete()
    messages.warning(request, "Invoice deleted 🗑️")
    return redirect("invoice_list")


# ==========================
# PAYMENTS CRUD
# ==========================
def _update_invoice_paid_flag(invoice: Invoice):
    total_paid = sum(p.amount for p in invoice.payments.all())
    invoice.paid = total_paid >= invoice.total_amount
    invoice.save(update_fields=["paid"])


@login_required
def payment_list(request):
    q = request.GET.get("q", "")
    payments = Payment.objects.select_related("invoice", "invoice__order", "invoice__order__customer").order_by("-payment_date")
    if q:
        payments = payments.filter(
            Q(id__icontains=q) |
            Q(invoice__id__icontains=q) |
            Q(invoice__order__customer__name__icontains=q) |
            Q(payment_method__icontains=q)
        )
    return render(request, "payment_list.html", {"payments": payments, "q": q})


@login_required
def payment_create(request):
    if request.method == "POST":
        form = PaymentForm(request.POST, request.FILES)
        if form.is_valid():
            payment = form.save()
            _update_invoice_paid_flag(payment.invoice)
            messages.success(request, "Payment recorded ✅")
            return redirect("payment_list")
        messages.error(request, "Could not record payment ❌")
    else:
        form = PaymentForm()
    return render(request, "payment_form.html", {"form": form})


@login_required
def payment_create_for_invoice(request, invoice_id):
    invoice = get_object_or_404(Invoice, pk=invoice_id)
    if request.method == "POST":
        form = PaymentForm(request.POST, request.FILES, initial={"invoice": invoice})
        if form.is_valid():
            payment = form.save(commit=False)
            payment.invoice = invoice
            payment.save()
            _update_invoice_paid_flag(invoice)
            messages.success(request, f"Payment added to Invoice #{invoice.id} ✅")
            return redirect("payment_list")
        messages.error(request, "Could not add payment ❌")
    else:
        form = PaymentForm(initial={"invoice": invoice})
        form.fields["invoice"].disabled = True
    return render(request, "payment_form.html", {"form": form, "invoice": invoice})


@login_required
def payment_update(request, pk):
    payment = get_object_or_404(Payment, pk=pk)
    if request.method == "POST":
        form = PaymentForm(request.POST, request.FILES, instance=payment)
        if form.is_valid():
            pay = form.save()
            _update_invoice_paid_flag(pay.invoice)
            messages.success(request, "Payment updated ✅")
            return redirect("payment_list")
        messages.error(request, "Could not update payment ❌")
    else:
        form = PaymentForm(instance=payment)
    return render(request, "payment_form.html", {"form": form, "payment": payment})


@login_required
def payment_delete(request, pk):
    payment = get_object_or_404(Payment, pk=pk)
    invoice = payment.invoice
    payment.delete()
    _update_invoice_paid_flag(invoice)
    messages.warning(request, "Payment deleted 🗑️")
    return redirect("payment_list")
