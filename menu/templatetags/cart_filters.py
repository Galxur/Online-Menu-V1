# templatetags/cart_filters.py
from django import template

register = template.Library()

@register.filter
def get_cart_item_info(cart_info, item_id):
    return cart_info.get(item_id, {})