from django import forms
from django.template.defaultfilters import slugify

from django.forms import inlineformset_factory
from .models import FoodItem, FoodCategory, CartItem, CartItemAdditional, FoodCart
from django.forms import inlineformset_factory
from .models import FoodItem, FoodItemAdditional


FoodItemAdditionalFormSet = inlineformset_factory(
    FoodItem,
  FoodItemAdditional,
    fields = ['label', 'price', 'is_available'],
    extra=3,
    can_delete=False,
    validate_min=False,
)




class FoodCategoryForm(forms.ModelForm):
    class Meta:
        model = FoodCategory
        fields = '__all__'
        widgets = {
            'description': forms.Textarea(attrs={'rows': 3}),
        }


class FoodItemForm(forms.ModelForm):
    class Meta:
        model = FoodItem
        fields = '__all__'
        widgets = {
            'description': forms.Textarea(attrs={'rows': 4}),
            'price': forms.NumberInput(attrs={'step': '0.01'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['category'].queryset = FoodCategory.objects.all().order_by('name')


class AddToCartForm(forms.ModelForm):
    include_additional = forms.ModelChoiceField(
        queryset=FoodItemAdditional.objects.all(),
        required=False,
        empty_label="بدون افزودنی"
    )

    class Meta:
        model = CartItem
        fields = ['quantity','include_additional']
        widgets = {
            'quantity': forms.NumberInput(attrs={
                'min': '1',
                'class': 'quantity-input',
                'value': '1'
            }),
        }

    def __init__(self, *args, **kwargs):
        self.food_item = kwargs.pop('food_item', None)
        super().__init__(*args, **kwargs)




class UpdateCartForm(forms.ModelForm):
    class Meta:
        model = CartItem
        fields = ['quantity']
        widgets = {
            'quantity': forms.NumberInput(attrs={
                'min': '1',
                'class': 'quantity-input'
            }),
        }


class QuickAddToCartForm(forms.Form):
    food_item_id = forms.IntegerField(widget=forms.HiddenInput())
    quantity = forms.IntegerField(
        initial=1,
        min_value=1,
        widget=forms.NumberInput(attrs={
            'class': 'quick-quantity-input',
            'min': '1'
        })
    )


class FoodItemCreate(forms.ModelForm):
    category_type = forms.ChoiceField(
        choices=FoodCategory.CategoryType.choices,
        label="Category Type",
        widget=forms.Select(attrs={'class': 'form-control'})
    )

    class Meta:
        model = FoodItem
        fields = ['id','name', 'description', 'price', 'image', 'preparing_time','is_available',
                ]
        widgets = {
            'description': forms.Textarea(attrs={'rows': 3}),

        }

        # Remove 'category' from fields since we're using category_type instead

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if self.instance.pk and self.instance.category:
            self.initial['category_type'] = self.instance.category.category_type
        # if not self.instance.has_additional_option:
        #     self.fields['additional_option_label'].required = False
        #     self.fields['additional_option_price'].required = False
    def save(self, commit=True):
        # Get or create the category based on type
        category_type = self.cleaned_data['category_type']
        category, created = FoodCategory.objects.get_or_create(
            category_type=category_type,
            defaults={'name': category_type, 'slug': slugify(category_type)}
        )
        self.instance.category = category
        return super().save(commit=commit)

class CartMessageForm(forms.ModelForm):
    class Meta:
        model = FoodCart
        fields = ['message']
        widgets = {
            'message': forms.Textarea(attrs={'rows': 3,
                                             'placeholder': 'یادداشت...',
                                             'class': 'message-box'
                                             }
                                      ),
        }