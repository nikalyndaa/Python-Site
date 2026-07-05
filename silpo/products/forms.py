from django import forms
from .models import Product, ProductImage
from categories.models import Category


class ProductForm(forms.ModelForm):
    category = forms.ModelChoiceField(
        label="Категорія",
        queryset=Category.objects.all(),
        widget=forms.Select(attrs={
            'class': 'w-full rounded-lg border border-gray-700 bg-gray-900 px-4 py-3 text-white focus:border-indigo-500 focus:outline-none',
        })
    )

    name = forms.CharField(
        label='Назва продукту',
        max_length=255,
        widget=forms.TextInput(attrs={
            'class': 'w-full rounded-lg border border-gray-700 bg-gray-900 px-4 py-3 text-white placeholder-gray-500 focus:border-indigo-500 focus:outline-none',
            'placeholder': 'Назва продукту...',
        })
    )

    description = forms.CharField(
        label='Опис',
        required=False,
        widget=forms.Textarea(attrs={
            'class': 'w-full rounded-lg border border-gray-700 bg-gray-900 px-4 py-3 text-white placeholder-gray-500 focus:border-indigo-500 focus:outline-none',
            'rows': 4,
            'placeholder': 'Опис продукту...',
        })
    )

    slug = forms.SlugField(
        label='Slug',
        required=False,
        widget=forms.TextInput(attrs={
            'class': 'w-full rounded-lg border border-gray-700 bg-gray-900 px-4 py-3 text-white placeholder-gray-500 focus:border-indigo-500 focus:outline-none',
            'placeholder': 'product-name',
        })
    )

    price = forms.DecimalField(
        label='Ціна',
        min_value=0,
        widget=forms.NumberInput(attrs={
            'class': 'w-full rounded-lg border border-gray-700 bg-gray-900 px-4 py-3 text-white placeholder-gray-500 focus:border-indigo-500 focus:outline-none',
            'step': '0.01',
            'placeholder': '0.00',
        })
    )

    class Meta:
        model = Product
        fields = (
            'category',
            'name',
            'description',
            'slug',
            'price',
        )

    def clean_name(self):
        name = self.cleaned_data.get('name')
        qs = Product.objects.filter(name=name)
        if self.instance.pk:
            qs = qs.exclude(pk=self.instance.pk)
        if qs.exists():
            raise forms.ValidationError(
                "Продукт з такою назвою вже існує."
            )

        return name
    