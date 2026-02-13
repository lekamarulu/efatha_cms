from django import forms

from .models import Branch, Currency, DefaultInfo, Department, Ministry, Position, Region


base_input = "w-full rounded-lg border border-gray-300 bg-transparent px-4 py-2.5 text-sm text-gray-800 focus:border-brand-300 focus:outline-hidden focus:ring-3 focus:ring-brand-500/10 dark:border-gray-700 dark:bg-gray-900 dark:text-white/90"


class BranchForm(forms.ModelForm):
    class Meta:
        model = Branch
        fields = ["branch_ref", "name_lang1", "region", "region_ref", "latitude", "longitude", "is_collection", "date_created"]
        widgets = {
            "branch_ref": forms.TextInput(attrs={"class": base_input}),
            "name_lang1": forms.TextInput(attrs={"class": base_input}),
            "region": forms.Select(attrs={"class": base_input}),
            "region_ref": forms.TextInput(attrs={"class": base_input}),
            "latitude": forms.NumberInput(attrs={"class": base_input}),
            "longitude": forms.NumberInput(attrs={"class": base_input}),
            "date_created": forms.DateInput(attrs={"class": base_input, "type": "date"}),
        }


class RegionForm(forms.ModelForm):
    class Meta:
        model = Region
        fields = ["region_ref", "name_lang1", "name_lang2"]
        widgets = {
            "region_ref": forms.TextInput(attrs={"class": base_input}),
            "name_lang1": forms.TextInput(attrs={"class": base_input}),
            "name_lang2": forms.TextInput(attrs={"class": base_input}),
        }


class DepartmentForm(forms.ModelForm):
    class Meta:
        model = Department
        fields = ["department_ref", "name_lang1", "name_lang2", "leadership_type"]
        widgets = {
            "department_ref": forms.TextInput(attrs={"class": base_input}),
            "name_lang1": forms.TextInput(attrs={"class": base_input}),
            "name_lang2": forms.TextInput(attrs={"class": base_input}),
            "leadership_type": forms.TextInput(attrs={"class": base_input}),
        }


class MinistryForm(forms.ModelForm):
    class Meta:
        model = Ministry
        fields = ["name_lang1", "name_lang2"]
        widgets = {
            "name_lang1": forms.TextInput(attrs={"class": base_input}),
            "name_lang2": forms.TextInput(attrs={"class": base_input}),
        }


class PositionForm(forms.ModelForm):
    class Meta:
        model = Position
        fields = ["name_lang1", "name_lang2"]
        widgets = {
            "name_lang1": forms.TextInput(attrs={"class": base_input}),
            "name_lang2": forms.TextInput(attrs={"class": base_input}),
        }


class CurrencyForm(forms.ModelForm):
    class Meta:
        model = Currency
        fields = ["currency_ref", "name_lang1", "name_lang2", "is_local"]
        widgets = {
            "currency_ref": forms.TextInput(attrs={"class": base_input}),
            "name_lang1": forms.TextInput(attrs={"class": base_input}),
            "name_lang2": forms.TextInput(attrs={"class": base_input}),
        }


class DefaultInfoForm(forms.ModelForm):
    class Meta:
        model = DefaultInfo
        exclude = ["logo"]
        widgets = {
            "church_abbr": forms.TextInput(attrs={"class": base_input}),
            "church_name": forms.TextInput(attrs={"class": base_input}),
            "collection_branch": forms.Select(attrs={"class": base_input}),
            "branch_ref": forms.TextInput(attrs={"class": base_input}),
            "vision": forms.Textarea(attrs={"class": base_input, "rows": 3}),
            "mission": forms.Textarea(attrs={"class": base_input, "rows": 3}),
            "system_currency": forms.TextInput(attrs={"class": base_input}),
            "default_year": forms.TextInput(attrs={"class": base_input}),
        }
