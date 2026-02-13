from django import forms

from .models import AccountingDonor, AccountingProject, AccountingPledge


base_input = "w-full rounded-lg border border-gray-300 bg-transparent px-4 py-2.5 text-sm text-gray-800 focus:border-brand-300 focus:outline-hidden focus:ring-3 focus:ring-brand-500/10 dark:border-gray-700 dark:bg-gray-900 dark:text-white/90"


class AccountingDonorForm(forms.ModelForm):
    class Meta:
        model = AccountingDonor
        fields = ["donor_type", "member", "full_name", "phone", "address", "contact_person"]
        widgets = {
            "donor_type": forms.TextInput(attrs={"class": base_input}),
            "member": forms.Select(attrs={"class": base_input}),
            "full_name": forms.TextInput(attrs={"class": base_input}),
            "phone": forms.TextInput(attrs={"class": base_input}),
            "address": forms.TextInput(attrs={"class": base_input}),
            "contact_person": forms.TextInput(attrs={"class": base_input}),
        }


class AccountingProjectForm(forms.ModelForm):
    class Meta:
        model = AccountingProject
        fields = [
            "branch",
            "branch_ref",
            "project_code",
            "project_name",
            "project_description",
            "center",
            "income_account",
            "department",
            "start_date",
            "end_date",
            "target_amount",
            "is_open",
        ]
        widgets = {
            "branch": forms.Select(attrs={"class": base_input}),
            "branch_ref": forms.TextInput(attrs={"class": base_input, "readonly": "readonly"}),
            "project_code": forms.TextInput(attrs={"class": base_input}),
            "project_name": forms.TextInput(attrs={"class": base_input}),
            "project_description": forms.TextInput(attrs={"class": base_input}),
            "center": forms.Select(attrs={"class": base_input}),
            "income_account": forms.Select(attrs={"class": base_input}),
            "department": forms.Select(attrs={"class": base_input}),
            "start_date": forms.DateInput(attrs={"class": base_input, "type": "date"}),
            "end_date": forms.DateInput(attrs={"class": base_input, "type": "date"}),
            "target_amount": forms.NumberInput(attrs={"class": base_input}),
        }

    def clean(self):
        cleaned_data = super().clean()
        branch = cleaned_data.get("branch")
        if branch:
            cleaned_data["branch_ref"] = branch.branch_ref
        return cleaned_data


class AccountingPledgeForm(forms.ModelForm):
    class Meta:
        model = AccountingPledge
        fields = [
            "project",
            "donor",
            "income_account",
            "pledge_code",
            "pledge_description",
            "pledge_amount",
            "paid_amount",
            "balance",
            "pledge_date",
            "currency_ref",
            "branch",
            "branch_ref",
        ]
        widgets = {
            "project": forms.Select(attrs={"class": base_input}),
            "donor": forms.Select(attrs={"class": base_input}),
            "income_account": forms.Select(attrs={"class": base_input}),
            "pledge_code": forms.TextInput(attrs={"class": base_input}),
            "pledge_description": forms.TextInput(attrs={"class": base_input}),
            "pledge_amount": forms.NumberInput(attrs={"class": base_input}),
            "paid_amount": forms.NumberInput(attrs={"class": base_input}),
            "balance": forms.NumberInput(attrs={"class": base_input}),
            "pledge_date": forms.DateInput(attrs={"class": base_input, "type": "date"}),
            "currency_ref": forms.TextInput(attrs={"class": base_input}),
            "branch": forms.Select(attrs={"class": base_input}),
            "branch_ref": forms.TextInput(attrs={"class": base_input, "readonly": "readonly"}),
        }

    def clean(self):
        cleaned_data = super().clean()
        branch = cleaned_data.get("branch")
        if branch:
            cleaned_data["branch_ref"] = branch.branch_ref
        return cleaned_data
