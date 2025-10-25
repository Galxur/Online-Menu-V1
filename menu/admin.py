from django.contrib import admin
from .models import FoodCategory, FoodItem, FoodCart, CartItem , FoodItemAdditional


class FoodItemInline(admin.TabularInline):
    model = FoodItem
    extra = 1
    fields = ('name', 'price', 'is_available')
    ordering = ('name',)


@admin.register(FoodCategory)
class FoodCategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug', 'food_items_count')
    prepopulated_fields = {'slug': ('name',)}  # Only if you have slug field in FoodCategory
    inlines = [FoodItemInline]

    def food_items_count(self, obj):
        return obj.fooditem_set.count()

    food_items_count.short_description = "Number of Items"


class FoodItemAdditionalInline(admin.TabularInline):
    model = FoodItemAdditional
    extra = 1

@admin.register(FoodItem)
class FoodItemAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'price', 'is_available')
    inlines = [FoodItemAdditionalInline]

    list_filter = ('category', 'is_available')
    search_fields = ('name', 'description')
    list_editable = ('price', 'is_available')
    # Removed prepopulated_fields since slug doesn't exist in FoodItem
    fieldsets = (
        (None, {
            'fields': ('name', 'category', 'price')
        }),
        ('Details', {
            'fields': ('description', 'image', 'is_available'),
            'classes': ('collapse',)
        }),
        ('Additional Option', {
            'fields': ('has_additional_option', 'additional_option_label', 'additional_option_price'),
            'classes': ('collapse',)
        }),
    )


class CartItemInline(admin.TabularInline):
    model = CartItem
    extra = 0
    fields = ('food_item', 'quantity', 'total_price')
    readonly_fields = ('total_price',)

    def total_price(self, obj):
        return obj.total_price()

    total_price.short_description = "Total Price"


@admin.register(FoodCart)
class FoodCartAdmin(admin.ModelAdmin):
    list_display = ('user', 'created_at', 'updated_at', 'total_cart_price')
    list_filter = ('created_at', 'updated_at')
    search_fields = ('user__username',)
    inlines = [CartItemInline]

    def total_cart_price(self, obj):
        return obj.total_price()

    total_cart_price.short_description = "Total Cart Price"


@admin.register(CartItem)
class CartItemAdmin(admin.ModelAdmin):
    list_display = ('cart', 'food_item', 'quantity', 'total_price')
    list_filter = ('cart__user',)
    search_fields = ('food_item__name',)

    def total_price(self, obj):
        return obj.total_price()

    total_price.short_description = "Total Price"