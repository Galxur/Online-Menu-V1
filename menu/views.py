from django.views.generic import ListView, TemplateView
from django.views.generic.edit import CreateView, UpdateView, DeleteView, FormView , View
from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import redirect, get_object_or_404
from django.urls import reverse_lazy
from .form import FoodItemCreate, FoodItemAdditionalFormSet, AddToCartForm , CartMessageForm
from django.contrib import messages
from .models import (FoodItem, FoodCategory, FoodCart, CartItem, CartItemAdditional, FoodItemAdditional,
                     get_or_create_active_cart, OrderHistory, OrderHistoryItemAdditional, OrderHistoryItem)
from django.shortcuts import render, get_object_or_404, redirect
from django.utils import timezone
from django.contrib.auth import get_user_model, login


PERMANENT_LOGIN_TOKENS = {

    "c017be11":"میز1",
    "0986a4ed": "میز1",

    "c2daca6a":"میز2",
    "8f97490e": "میز2",

    "83457ca0": "میز3",
    "2bd5ccfd": "میز3",

}


class ManageFoodAdditionalsView(View,LoginRequiredMixin):
    template_name = 'menu/manage_additionals.html'

    def get_food_item(self, pk):
        return get_object_or_404(FoodItem, pk=pk)

    def get(self, request, pk):
        food_item = self.get_food_item(pk)
        formset = FoodItemAdditionalFormSet(instance=food_item)
        return render(request, self.template_name, {
            'food_item': food_item,
            'formset': formset
        })

    def post(self, request, pk):
        food_item = self.get_food_item(pk)
        formset = FoodItemAdditionalFormSet(request.POST, instance=food_item)

        # Uncomment if you want to allow skipping empty rows
        # for form in formset.forms:
        #     if not form.cleaned_data.get('label') and not form.cleaned_data.get('price'):
        #         form.empty_permitted = True

        if formset.is_valid():
            formset.save()
            return redirect(f'/menu/food-additional/{pk}/')  # Refresh after save
        else:
            print(formset.errors)

        return render(request, self.template_name, {
            'food_item': food_item,
            'formset': formset
        })


class DeleteAdditionalView(DeleteView,LoginRequiredMixin):
    def post(self, request, pk):
        additional = get_object_or_404(FoodItemAdditional, pk=pk)
        food_id = additional.food_item.id
        additional.delete()
        messages.success(request, 'آیتم اضافه حدف شد',extra_tags='success')
        return redirect('menu:food-additional',food_id)





class MenuView(ListView,LoginRequiredMixin):
    template_name = 'menu/menu5.html'
    context_object_name = 'food_items'

    def get_queryset(self):
        # Get all food items with their categories
        return FoodItem.objects.filter(is_available=True).select_related('category').prefetch_related('additionals')[0:100]

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        cart_item_info = {}
        cart_item_ids = []
        cart_quantities = {}
        total_quantity = 0
        if self.request.user.is_authenticated:
            cart = get_or_create_active_cart(self.request.user)
            items = cart.items.select_related('food_item')
            # Get item IDs and total quantity
            cart_item_ids = list(cart.items.values_list('food_item_id', flat=True))



            for item in items:
                cart_item_info[item.food_item.id] = {
                    'quantity': item.quantity,

                }
                cart_item_ids.append(item.food_item.id)
                cart_quantities[item.food_item.id] = item.quantity
                total_quantity += item.quantity

            context['cart_item_count'] = items.count()
        else:
            # If using sessions for unauthenticated users (optional)
            cart = self.request.session.get('cart', {})

        # Add to context
        has_orders = FoodCart.objects.filter(
            user=self.request.user,
        checkout_time__isnull=False,
        ).exists()

        context['has_orders'] = has_orders
        context['cart_item_info'] = cart_item_info
        context['cart_quantity'] = total_quantity
        context['cart_item_ids'] = cart_item_ids
        context['total_quantities'] = cart_quantities
        # Category filtering
        category_types = ['drink', 'dish','fast_food','desert','salad','vegetarian']
        category_items = {}

        for cat_type in category_types:
            category_items[cat_type] = FoodItem.objects.filter(
                category__category_type=cat_type,
                is_available=True
            ).select_related('category')

        context['category_items'] = category_items
        context['categories'] = FoodCategory.objects.select_related('category')

        return context



class AddToCartView(LoginRequiredMixin, FormView):
    model = CartItem
    form_class = AddToCartForm
    fields = ['quantity']

    def form_valid(self, form):
        food_item = get_object_or_404(FoodItem, pk=self.kwargs.get('pk'))
        cart = get_or_create_active_cart(self.request.user)
        cart_item, created = CartItem.objects.get_or_create(
            cart=cart,
            food_item=food_item,
            defaults={'quantity': form.cleaned_data['quantity']}
        )
        if not created:
            cart_item.quantity += form.cleaned_data['quantity']
            cart_item.save()


        # Handle additional items
        for key, value in self.request.POST.items():
            if key.startswith('additional_'):
                try:
                    additional_id = int(key.split('_')[1])
                    quantity = int(value)
                    if quantity > 0:
                        additional = FoodItemAdditional.objects.get(pk=additional_id)
                        CartItemAdditional.objects.create(
                            cart_item=cart_item,
                            additional=additional,
                            quantity=quantity
                        )
                except (ValueError, FoodItemAdditional.DoesNotExist):
                    continue




        messages.success(self.request, f"{food_item.name} به لیست سفارشات اضافه شد"

                         , extra_tags="success")
        return redirect('menu:menu')

    def form_invalid(self, form):
        messages.error(self.request, "There was an error adding to your cart.")
        return redirect('menu:menu')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        food_item = get_object_or_404(FoodItem, pk=self.kwargs.get('pk'))
        context['food_item'] = food_item
        return context

class UpdateCartItemView(LoginRequiredMixin, UpdateView):
    model = CartItem
    fields = ['quantity']
    success_url = reverse_lazy('menu:view_cart')

    def get_object(self):
        food_item = get_object_or_404(CartItem, pk=self.kwargs.get('pk'))
        messages.success(self.request,
                         f"تعداد سفارشات    {food_item.food_item}  شما تغییر کرد ",
                         extra_tags="success")

        return get_object_or_404(
            CartItem,
            pk=self.kwargs.get('pk'),
            cart__user=self.request.user
        )



class RemoveFromCartView(LoginRequiredMixin, DeleteView):
    model = CartItem
    template_name = 'menu/delete_confirm.html'
    success_url = reverse_lazy('menu:view_cart')

    def get_object(self):
        return get_object_or_404(
            CartItem,
            pk=self.kwargs.get('pk'),
            cart__user=self.request.user
        )


class CartView(LoginRequiredMixin, TemplateView):
    template_name = 'menu/cart.html'

    def get_queryset(self):
        # Get all food items with their categories
        return FoodItem.objects.filter(is_available=True).select_related('category').prefetch_related('additionals')
    def get_queryset(self):
        # Get all food items with their categories
        return FoodItem.objects.filter(is_available=True)
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        cart = get_or_create_active_cart(self.request.user)


        context['cart'] = cart
        context['cart_items'] = cart.items.select_related('food_item')
        context['total_price'] = cart.total_price()
        context['form'] = CartMessageForm(instance=cart)

        category_types = ['drink', 'dish', 'fast_food', 'desert', 'salad', 'vegetarian']
        category_items = {}

        for cat_type in category_types:
            category_items[cat_type] = FoodItem.objects.filter(
                category__category_type=cat_type,
            is_available = True
            ).select_related('category')

        context['category_items'] = category_items
        context['categories'] = FoodCategory.objects.select_related('category')
        return context


class CreateFood(CreateView,LoginRequiredMixin):
    model = FoodItem
    form_class = FoodItemCreate
    template_name = 'menu/add_food.html'
    success_url = reverse_lazy('menu:menu')  # Change to your menu URL name

    def form_valid(self, form):
        form.instance.added_by = self.request.user
        messages.success(self.request,'آیتم به منو اضافه شد',extra_tags="success-order")
        return super().form_valid(form)




class MenuListView(ListView,LoginRequiredMixin):
    model = FoodItem
    template_name = 'menu/menu_list.html'
    context_object_name = 'food_items'


def get_queryset(self):
    # Get all food items with their categories
    return FoodItem.objects.all()

def get_context_data(self, **kwargs):
    context = super().get_context_data(**kwargs)
    context['food_items'] = FoodCategory.objects.all()
    return context


class MenuUpdateView(UpdateView,LoginRequiredMixin):
    model = FoodItem
    form_class = FoodItemCreate
    success_url = reverse_lazy('menu:list-menu')
    template_name = 'menu/add_food.html'
    def get_object(self):
        return get_object_or_404(FoodItem, pk=self.kwargs['pk'])

class MenuDeleteView(DeleteView):
    model = FoodItem
    template_name = 'menu/delete_confirm2.html'
    success_url = reverse_lazy('menu:list-menu')

    def get_object(self):
        return get_object_or_404(
            FoodItem, pk=self.kwargs['pk']
        )



class AddToCartFromCart(LoginRequiredMixin, CreateView):
    model = CartItem
    fields = ['quantity']

    def form_valid(self, form):
        food_item = get_object_or_404(FoodItem, pk=self.kwargs.get('pk'))
        cart = get_or_create_active_cart(self.request.user)

        # Check if item already in cart
        cart_item, created = CartItem.objects.get_or_create(
            cart=cart,
            food_item=food_item,
            defaults={'quantity': form.cleaned_data['quantity']}
        )

        if not created:
            cart_item.quantity += form.cleaned_data['quantity']
            cart_item.save()

        messages.success(self.request, f"{food_item.name} به لیست سفارشات اضافه شد", extra_tags="success")
        return redirect('menu:view_cart')

    def form_invalid(self, form):
        messages.error(self.request, "There was an error adding to your cart.")
        return redirect('menu:menu')


class UpdateAdditionalQuantityView(LoginRequiredMixin, UpdateView):
    model = CartItem
    fields = ['quantity']
    template_name = 'menu/cart.html'
    success_url = reverse_lazy('menu:view_cart')  # Adjust to your cart URL name

    def form_valid(self, form):
        form.save()
        messages.success(self.request, "Additional quantity updated")
        return redirect('menu:view_cart')
    def get_queryset(self):
        return CartItemAdditional.objects.filter(cart_item__cart__user=self.request.user)


class AddAdditionalToCartItemView(LoginRequiredMixin, View):
    def post(self, request, pk):
        cart_item = get_object_or_404(CartItem, pk=pk, cart__user=request.user)

        for key, value in request.POST.items():
            if key.startswith('additional_'):
                try:
                    additional_id = int(key.split('_')[1])
                    quantity = int(value)

                    additional = FoodItemAdditional.objects.get(pk=additional_id)
                        # Avoid duplicates
                    existing = CartItemAdditional.objects.filter(cart_item=cart_item, additional=additional).first()
                    if existing:
                        if quantity == 0:
                            existing.delete()
                        else:
                            existing.quantity = quantity
                            existing.save()
                    else:
                        if quantity > 0:
                            CartItemAdditional.objects.create(
                                cart_item=cart_item,
                                additional=additional,
                                quantity=quantity
                            )
                except (ValueError, FoodItemAdditional.DoesNotExist):
                    continue

        messages.success(request, "افزودنی‌های جدید به آیتم اضافه شدند")
        return redirect('menu:view_cart')

class FoodOrderView(ListView,LoginRequiredMixin):
    model = CartItem
    template_name = 'menu/order.html'
    context_object_name = 'cart_items'

    def get_queryset(self):
        qs = (
            CartItem.objects
            .select_related('cart', 'food_item', 'cart__user')
            .prefetch_related(
                'additional_items__additional',
                'food_item__additionals'
            )
            .order_by('cart__checkout_time', '-pk')  # Order by cart first
        )
        if not self.request.user.is_staff:
            qs = qs.filter(cart__user=self.request.user)

        return qs

class CheckoutView(LoginRequiredMixin, View):
    def post(self, request, *args, **kwargs):
        cart = FoodCart.objects.filter(user=request.user, checkout_time__isnull=True).first()
        if not cart:
            messages.error(request, "هیچ سفارش فعالی یافت نشد")
            return redirect('menu:view_cart')

        form = CartMessageForm(request.POST, instance=cart)

        if form.is_valid():
            cart = form.save(commit=False)
            cart.checkout_time = timezone.now()
            cart.save()

            new_cart = FoodCart.objects.get(user=request.user,message=cart.message)

            history = OrderHistory.objects.create(
                user=request.user,
                message=new_cart.message
            )

            for item in new_cart.items.all():
                history_item = OrderHistoryItem.objects.create(
                    order=history,
                    food_item=item.food_item,
                    quantity=item.quantity
                )
                for add in item.additional_items.all():
                    OrderHistoryItemAdditional.objects.create(
                        order_item=history_item,
                        additional=add.additional,
                        quantity=add.quantity
                    )


            # Create fresh empty cart
            FoodCart.objects.create(user=request.user)

            messages.success(request, "سفارش شما ثبت شد ✅", extra_tags="success-order")
        else:
            messages.error(request, "لطفا اطلاعات را بررسی کنید ❌")
            return redirect('menu:view_cart')




        return redirect('menu:food-orders-view')

class OrderDeleteView(DeleteView,LoginRequiredMixin):
    def post(self, request, pk):
        cart = get_object_or_404(FoodCart,pk=pk)
        cart.delete()
        messages.success(request, "سفارش انجام شد !",extra_tags="success")
        return redirect('menu:food-orders-view')


class OrderHistoryView(LoginRequiredMixin, ListView):
    model = OrderHistory
    template_name = 'menu/order_history.html'
    context_object_name = 'orders'

    def get_queryset(self):
        return (
            OrderHistory.objects
            .select_related('user')
            .prefetch_related('items__additionals')
            .order_by('-created_at')
        )




def permanent_login(request, token):
    username = PERMANENT_LOGIN_TOKENS.get(token)
    if username:
        User = get_user_model()
        try:
            user = User.objects.get(username=username)
            login(request, user)
            return redirect('menu:menu')  # Change to where you want them to land
        except User.DoesNotExist:
            pass
    return redirect('menu:not-found')


def handler400(request, exception):
    return render(request, 'errors/400.html', status=400)

def handler403(request, exception):
    return render(request, 'errors/403.html', status=403)

def handler404(request, exception):
    return render(request, 'errors/404.html', status=404)

def handler500(request):
    return render(request, 'errors/500.html', status=500)

def notfound(request):
    return render(request, 'errors/404.html')