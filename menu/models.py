from datetime import timezone
from random import choice
from zoneinfo import ZoneInfo

from django.utils.text import slugify
from django.contrib.auth.models import User
from django.db import models
from django.core.validators import MinValueValidator
from django.utils import timezone
import pytz


class FoodCategory(models.Model):
    class CategoryType(models.TextChoices):
        نوشیدنی = 'Drink'
        ظرف = 'Dish'
        فست_فود = 'Fast Food'
        دسر = 'Desert'
        سالاد = 'Salad'
        گیاهی = 'Vegetarian'

    category_type = models.CharField(
        max_length=20,
        choices=CategoryType.choices,
        default=CategoryType.ظرف,
        verbose_name="دسته بندی"
    )
    name = models.CharField(max_length=50,)
    slug = models.SlugField(unique=True, blank=True)
    description = models.TextField(blank=True)

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.name} ({self.get_category_type_display()})"  # This will show both name and type



class FoodItem(models.Model):
    name = models.CharField(max_length=100,verbose_name='اسم')
    description = models.TextField(verbose_name='توضیحات')
    price = models.IntegerField(
        validators=[MinValueValidator(0)],
        verbose_name='قیمت (بدون 3 صفر)'
    )
    category = models.ForeignKey('FoodCategory', on_delete=models.CASCADE, default='Dish',
                                 verbose_name='دسته بندی')
    image = models.ImageField(upload_to='menu_images/', blank=True, default='images/default.png',
                              verbose_name='عکس غذا')
    is_available = models.BooleanField(default=True,verbose_name='موجودی')
    preparing_time = models.TimeField(blank=True, null=True,verbose_name='زمان آماده سازی (00:30:00)')



    def get_ready_time(self, buffer_minutes=30,buffer_hours=12):
        """Returns ready time + buffer (default: 30 mins) in Tehran time."""
        tehran_tz = pytz.timezone('Asia/Tehran')
        now = timezone.now().astimezone(tehran_tz)

        prep_delta = timezone.timedelta(
            hours=self.preparing_time.hour,
            minutes=self.preparing_time.minute
        )

        buffer_delta = timezone.timedelta(minutes=buffer_minutes,hours=buffer_hours)  # Extra 30 mins
        ready_time = now + prep_delta + buffer_delta

        return ready_time.strftime("%H:%M")

    def __str__(self):
        return self.name

class FoodCart(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    message = models.TextField(blank=True,null=True)
    checkout_time = models.DateTimeField(blank=True, null=True)  # ✅ New field

    def total_price(self):
        return sum(item.total_price() for item in self.items.all())

    def added_time(self, buffer_hours=-8):
        prep_delta = timezone.timedelta(
            hours=self.checkout_time.hour,
            minutes=self.checkout_time.minute
        )
        buffer_delta = timezone.timedelta(hours=buffer_hours)
        total_time = buffer_delta + prep_delta

        # Convert timedelta to total seconds and then to hours and minutes
        total_seconds = int(total_time.total_seconds())
        hours = total_seconds // 3600
        minutes = (total_seconds % 3600) // 60

        # Format as HH:MM
        return f"{hours:02d}:{minutes:02d}"


    def __str__(self):
        return f"Cart for {self.user.username}"


class FoodItemAdditional(models.Model):
    food_item = models.ForeignKey(FoodItem, related_name='additionals', on_delete=models.CASCADE)
    label = models.CharField(max_length=100,verbose_name='اسم')
    price = models.IntegerField(
        validators=[MinValueValidator(0)],
        verbose_name='قیمت ( بدون 3 صفر)'
    )
    is_available = models.BooleanField(default=True,verbose_name='موجودی')

    def __str__(self):
        return f"{self.label} ({self.food_item.name})"




class CartItem(models.Model):
    cart = models.ForeignKey(FoodCart, related_name='items', on_delete=models.CASCADE)
    food_item = models.ForeignKey(FoodItem, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)
    added_at = models.DateTimeField(auto_now_add=True)

    def total_price(self):
        base_price = self.food_item.price * self.quantity
        additions_price = sum([
            ai.additional.price * ai.quantity
            for ai in self.additional_items.all() if ai.quantity > 0
        ]) * self.quantity  # multiply by food quantity
        return base_price + additions_price

    def added_at_time(self, buffer_minutes=30,buffer_hours=12):
        """Returns ready time + buffer (default: 30 mins) in Tehran time."""
        tehran_tz = pytz.timezone('Asia/Tehran')

        prep_delta = timezone.timedelta(
            hours=self.added_at.hour,
            minutes=self.added_at.minute
        )

        buffer_delta = timezone.timedelta(minutes=buffer_minutes,hours=buffer_hours)  # Extra 30 mins
        ready_time = tehran_tz.localize(timezone.now())

        return ready_time.strftime("%H:%M")


    def __str__(self):
        return f"{self.quantity} x {self.food_item.name}"


class CartItemAdditional(models.Model):
    cart_item = models.ForeignKey(CartItem, related_name='additional_items', on_delete=models.CASCADE)
    additional = models.ForeignKey(FoodItemAdditional, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)

    def __str__(self):
        return f"{self.quantity} x {self.additional.label} (for {self.cart_item.food_item.name})"


def get_or_create_active_cart(user):
    cart = FoodCart.objects.filter(user=user, checkout_time__isnull=True).first()
    if not cart:
        cart = FoodCart.objects.create(user=user)
    return cart




class OrderHistory(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    message = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    completed_at = models.DateTimeField(blank=True, null=True)



    def __str__(self):
        return f"Order #{self.id} by {self.user.username}"

class OrderHistoryItem(models.Model):
    order = models.ForeignKey(OrderHistory, related_name='items', on_delete=models.CASCADE)
    food_item = models.ForeignKey(FoodItem, on_delete=models.PROTECT)
    quantity = models.PositiveIntegerField(default=1)

class OrderHistoryItemAdditional(models.Model):
    order_item = models.ForeignKey(OrderHistoryItem, related_name='additionals', on_delete=models.CASCADE)
    additional = models.ForeignKey(FoodItemAdditional, on_delete=models.PROTECT)
    quantity = models.PositiveIntegerField(default=1)