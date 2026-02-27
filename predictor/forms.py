from django import forms


CONDITION_CHOICES = [
    (1, '1 - Poor'),
    (2, '2 - Fair'),
    (3, '3 - Good'),
    (4, '4 - Very Good'),
    (5, '5 - Excellent'),
]

YES_NO = [(0, 'No'), (1, 'Yes')]


class HouseForm(forms.Form):
    area = forms.IntegerField(
        label='Total Area (sq ft)',
        min_value=100, max_value=20000,
        widget=forms.NumberInput(attrs={'placeholder': 'e.g. 1500', 'class': 'form-input'})
    )
    bedrooms = forms.IntegerField(
        label='Bedrooms',
        min_value=1, max_value=10,
        widget=forms.NumberInput(attrs={'placeholder': 'e.g. 3', 'class': 'form-input'})
    )
    bathrooms = forms.IntegerField(
        label='Bathrooms',
        min_value=1, max_value=10,
        widget=forms.NumberInput(attrs={'placeholder': 'e.g. 2', 'class': 'form-input'})
    )
    floors = forms.IntegerField(
        label='Number of Floors',
        min_value=1, max_value=5,
        widget=forms.NumberInput(attrs={'placeholder': 'e.g. 2', 'class': 'form-input'})
    )
    garage = forms.IntegerField(
        label='Garage Spots',
        min_value=0, max_value=10,
        widget=forms.NumberInput(attrs={'placeholder': 'e.g. 1', 'class': 'form-input'})
    )
    age = forms.IntegerField(
        label='Age of House (years)',
        min_value=0, max_value=150,
        widget=forms.NumberInput(attrs={'placeholder': 'e.g. 10', 'class': 'form-input'})
    )
    distance_city = forms.FloatField(
        label='Distance from City Center (km)',
        min_value=0.1, max_value=200,
        widget=forms.NumberInput(attrs={'placeholder': 'e.g. 5.0', 'step': '0.1', 'class': 'form-input'})
    )
    condition = forms.ChoiceField(
        label='House Condition',
        choices=CONDITION_CHOICES,
        widget=forms.Select(attrs={'class': 'form-input'})
    )
    pool = forms.ChoiceField(
        label='Swimming Pool',
        choices=YES_NO,
        widget=forms.Select(attrs={'class': 'form-input'})
    )
    garden = forms.ChoiceField(
        label='Garden / Yard',
        choices=YES_NO,
        widget=forms.Select(attrs={'class': 'form-input'})
    )
