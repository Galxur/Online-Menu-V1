from django import template

register = template.Library()

@register.filter
def get_additional(additional_items, target_additional):
    """
    Returns the CartItemAdditional instance from a queryset of additional_items
    that matches the target_additional, or None if not found.
    """
    for ai in additional_items:
        if ai.additional == target_additional:
            return ai
    return None