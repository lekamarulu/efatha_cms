"""
Membership Forms
Forms for member management
"""
from django import forms
from django.urls import reverse_lazy
from django.utils.translation import gettext_lazy as _
from apps.global_setup.models import Branch, Branchcell
from .models import (
    Member,
    MemberBranch,
    MemberBranchChurchPosition,
    MemberBranchDepartmentLeadership,
    MemberBranchMinistry,
    MemberEducation,
    MemberOccupation,
    AttendanceService,
    AttendanceRecord,
)


class MemberForm(forms.ModelForm):
    """Form for creating and editing members."""
    GENDER_CHOICES = (
        ('Male', _('Male')),
        ('Female', _('Female')),
    )

    gender = forms.ChoiceField(
        choices=GENDER_CHOICES,
        widget=forms.Select(attrs={
            'class': 'w-full rounded-lg border border-gray-300 bg-transparent px-4 py-2.5 text-sm text-gray-800 focus:border-brand-300 focus:outline-hidden focus:ring-3 focus:ring-brand-500/10 dark:border-gray-700 dark:bg-gray-900 dark:text-white/90',
        })
    )
    branch = forms.ModelChoiceField(
        queryset=Branch.objects.none(),
        required=True,
        label=_("Branch"),
        widget=forms.Select(
            attrs={
                "class": "w-full rounded-lg border border-gray-300 bg-transparent px-4 py-2.5 text-sm text-gray-800 focus:border-brand-300 focus:outline-hidden focus:ring-3 focus:ring-brand-500/10 dark:border-gray-700 dark:bg-gray-900 dark:text-white/90",
            }
        ),
    )
    branch_cell = forms.ModelChoiceField(
        queryset=Branchcell.objects.none(),
        required=True,
        label=_("Branch Cell"),
        widget=forms.Select(
            attrs={
                "class": "w-full rounded-lg border border-gray-300 bg-transparent px-4 py-2.5 text-sm text-gray-800 focus:border-brand-300 focus:outline-hidden focus:ring-3 focus:ring-brand-500/10 dark:border-gray-700 dark:bg-gray-900 dark:text-white/90",
            }
        ),
    )

    class Meta:
        model = Member
        fields = [
            'full_name', 'gender', 'date_of_birth',
            'country_of_birth', 'region_of_birth', 'district_of_birth',
            'marital_status_id', 'num_child', 'num_dependant',
            'email', 'phone_number', 'date_of_salvation',
            'completed_growth_class', 'growth_class_level',
            'water_baptised', 'date_of_water_baptism',
            'holy_spirit_baptised'
        ]
        widgets = {
            'full_name': forms.TextInput(attrs={
                'class': 'w-full rounded-lg border border-gray-300 bg-transparent px-4 py-2.5 text-sm text-gray-800 focus:border-brand-300 focus:outline-hidden focus:ring-3 focus:ring-brand-500/10 dark:border-gray-700 dark:bg-gray-900 dark:text-white/90',
                'placeholder': _('Full Name'),
            }),
            'gender': forms.Select(attrs={
                'class': 'w-full rounded-lg border border-gray-300 bg-transparent px-4 py-2.5 text-sm text-gray-800 focus:border-brand-300 focus:outline-hidden focus:ring-3 focus:ring-brand-500/10 dark:border-gray-700 dark:bg-gray-900 dark:text-white/90',
            }),
            'date_of_birth': forms.DateInput(attrs={
                'type': 'date',
                'class': 'w-full rounded-lg border border-gray-300 bg-transparent px-4 py-2.5 text-sm text-gray-800 focus:border-brand-300 focus:outline-hidden focus:ring-3 focus:ring-brand-500/10 dark:border-gray-700 dark:bg-gray-900 dark:text-white/90',
            }),
            'email': forms.EmailInput(attrs={
                'class': 'w-full rounded-lg border border-gray-300 bg-transparent px-4 py-2.5 text-sm text-gray-800 focus:border-brand-300 focus:outline-hidden focus:ring-3 focus:ring-brand-500/10 dark:border-gray-700 dark:bg-gray-900 dark:text-white/90',
                'placeholder': _('Email Address'),
            }),
            'phone_number': forms.TextInput(attrs={
                'class': 'w-full rounded-lg border border-gray-300 bg-transparent px-4 py-2.5 text-sm text-gray-800 focus:border-brand-300 focus:outline-hidden focus:ring-3 focus:ring-brand-500/10 dark:border-gray-700 dark:bg-gray-900 dark:text-white/90',
                'placeholder': _('Phone Number'),
            }),
            'date_of_salvation': forms.DateInput(attrs={
                'type': 'date',
                'class': 'w-full rounded-lg border border-gray-300 bg-transparent px-4 py-2.5 text-sm text-gray-800 focus:border-brand-300 focus:outline-hidden focus:ring-3 focus:ring-brand-500/10 dark:border-gray-700 dark:bg-gray-900 dark:text-white/90',
            }),
            'date_of_water_baptism': forms.DateInput(attrs={
                'type': 'date',
                'class': 'w-full rounded-lg border border-gray-300 bg-transparent px-4 py-2.5 text-sm text-gray-800 focus:border-brand-300 focus:outline-hidden focus:ring-3 focus:ring-brand-500/10 dark:border-gray-700 dark:bg-gray-900 dark:text-white/90',
            }),
            'water_baptised': forms.CheckboxInput(attrs={
                'class': 'w-5 h-5 border-gray-300 rounded focus:ring-brand-500',
            }),
            'holy_spirit_baptised': forms.CheckboxInput(attrs={
                'class': 'w-5 h-5 border-gray-300 rounded focus:ring-brand-500',
            }),
            'completed_growth_class': forms.CheckboxInput(attrs={
                'class': 'w-5 h-5 border-gray-300 rounded focus:ring-brand-500',
            }),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["branch"].queryset = Branch.objects.order_by("name_lang1", "branch_ref")
        self.fields["branch"].widget.attrs.update(
            {
                "hx-get": reverse_lazy("membership:branch-cell-options"),
                "hx-target": "#id_branch_cell",
                "hx-trigger": "change",
                "hx-swap": "innerHTML",
                "hx-indicator": "#branch-cell-loading",
            }
        )
        base_class = (
            'w-full rounded-lg border border-gray-300 bg-transparent px-4 py-2.5 text-sm '
            'text-gray-800 focus:border-brand-300 focus:outline-hidden focus:ring-3 '
            'focus:ring-brand-500/10 dark:border-gray-700 dark:bg-gray-900 dark:text-white/90'
        )

        selected_branch = None
        branch_key = self.data.get("branch")
        if branch_key:
            try:
                selected_branch = Branch.objects.get(pk=branch_key)
            except (Branch.DoesNotExist, ValueError, TypeError):
                selected_branch = None
        elif self.instance and self.instance.pk:
            assignment = (
                MemberBranch.objects.filter(member=self.instance)
                .order_by("end_date", "-start_date", "-id")
                .first()
            )
            if assignment:
                selected_branch = assignment.branch
                self.initial.setdefault("branch", assignment.branch)
                branch_cell_obj = Branchcell.objects.filter(
                    branch=assignment.branch,
                    cell_id=assignment.church_cell,
                ).first()
                if branch_cell_obj:
                    self.initial.setdefault("branch_cell", branch_cell_obj)

        if selected_branch:
            self.fields["branch_cell"].queryset = Branchcell.objects.filter(branch=selected_branch).order_by(
                "name_lang1", "cell_id"
            )
        else:
            self.fields["branch_cell"].queryset = Branchcell.objects.none()

        for name, field in self.fields.items():
            widget = field.widget
            if isinstance(widget, forms.CheckboxInput):
                widget.attrs.setdefault('class', 'h-5 w-5 rounded border-gray-300 text-brand-600 focus:ring-brand-500')
                continue

            classes = widget.attrs.get('class', '').strip()
            if not classes:
                widget.attrs['class'] = base_class

            if isinstance(widget, forms.DateInput):
                widget.attrs.setdefault('type', 'date')

            if isinstance(widget, forms.NumberInput):
                widget.attrs.setdefault('min', '0')

            if isinstance(widget, forms.TextInput):
                widget.attrs.setdefault('placeholder', field.label)

    def clean(self):
        cleaned_data = super().clean()
        branch = cleaned_data.get("branch")
        branch_cell = cleaned_data.get("branch_cell")

        if not branch:
            self.add_error("branch", _("Branch is required."))
        if not branch_cell:
            self.add_error("branch_cell", _("Branch cell is required."))
        elif branch and branch_cell.branch_id != branch.id:
            self.add_error("branch_cell", _("Selected branch cell does not belong to the selected branch."))

        return cleaned_data



class MemberBranchForm(forms.ModelForm):
    """Form for member branch assignment."""

    class Meta:
        model = MemberBranch
        fields = [
            'member', 'member_ref', 'branch', 'branch_ref',
            'start_date', 'end_date', 'church_zone', 'church_cell',
            'street_residence', 'house_number', 'residence_detail',
            'housing_status_id', 'postal_address'
        ]
        widgets = {
            'member': forms.Select(attrs={
                'class': 'w-full rounded-lg border border-gray-300 bg-transparent px-4 py-2.5 text-sm text-gray-800 focus:border-brand-300 focus:outline-hidden focus:ring-3 focus:ring-brand-500/10 dark:border-gray-700 dark:bg-gray-900 dark:text-white/90',
            }),
            'branch': forms.Select(attrs={
                'class': 'w-full rounded-lg border border-gray-300 bg-transparent px-4 py-2.5 text-sm text-gray-800 focus:border-brand-300 focus:outline-hidden focus:ring-3 focus:ring-brand-500/10 dark:border-gray-700 dark:bg-gray-900 dark:text-white/90',
            }),
            'start_date': forms.DateInput(attrs={
                'type': 'date',
                'class': 'w-full rounded-lg border border-gray-300 bg-transparent px-4 py-2.5 text-sm text-gray-800 focus:border-brand-300 focus:outline-hidden focus:ring-3 focus:ring-brand-500/10 dark:border-gray-700 dark:bg-gray-900 dark:text-white/90',
            }),
            'end_date': forms.DateInput(attrs={
                'type': 'date',
                'class': 'w-full rounded-lg border border-gray-300 bg-transparent px-4 py-2.5 text-sm text-gray-800 focus:border-brand-300 focus:outline-hidden focus:ring-3 focus:ring-brand-500/10 dark:border-gray-700 dark:bg-gray-900 dark:text-white/90',
            }),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['member_ref'].widget.attrs.update({'readonly': 'readonly'})
        self.fields['branch_ref'].widget.attrs.update({'readonly': 'readonly'})


class MemberEducationForm(forms.ModelForm):
    """Form for member education."""

    class Meta:
        model = MemberEducation
        fields = ['member', 'member_ref', 'education_level', 'level_ref', 'institution', 'institution_ref', 'status']
        widgets = {
            'member': forms.Select(attrs={
                'class': 'w-full rounded-lg border border-gray-300 bg-transparent px-4 py-2.5 text-sm text-gray-800 focus:border-brand-300 focus:outline-hidden focus:ring-3 focus:ring-brand-500/10 dark:border-gray-700 dark:bg-gray-900 dark:text-white/90',
            }),
            'education_level': forms.Select(attrs={
                'class': 'w-full rounded-lg border border-gray-300 bg-transparent px-4 py-2.5 text-sm text-gray-800 focus:border-brand-300 focus:outline-hidden focus:ring-3 focus:ring-brand-500/10 dark:border-gray-700 dark:bg-gray-900 dark:text-white/90',
            }),
            'institution': forms.Select(attrs={
                'class': 'w-full rounded-lg border border-gray-300 bg-transparent px-4 py-2.5 text-sm text-gray-800 focus:border-brand-300 focus:outline-hidden focus:ring-3 focus:ring-brand-500/10 dark:border-gray-700 dark:bg-gray-900 dark:text-white/90',
            }),
            'status': forms.TextInput(attrs={
                'class': 'w-full rounded-lg border border-gray-300 bg-transparent px-4 py-2.5 text-sm text-gray-800 focus:border-brand-300 focus:outline-hidden focus:ring-3 focus:ring-brand-500/10 dark:border-gray-700 dark:bg-gray-900 dark:text-white/90',
            }),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['member_ref'].widget.attrs.update({'readonly': 'readonly'})
        self.fields['level_ref'].widget.attrs.update({'readonly': 'readonly'})
        self.fields['institution_ref'].widget.attrs.update({'readonly': 'readonly'})


class MemberOccupationForm(forms.ModelForm):
    """Form for member occupation."""

    class Meta:
        model = MemberOccupation
        fields = ['member', 'member_ref', 'occupation_type', 'company_name', 'specialisation', 'type_of_work', 'type_of_business']
        widgets = {
            'member': forms.Select(attrs={
                'class': 'w-full rounded-lg border border-gray-300 bg-transparent px-4 py-2.5 text-sm text-gray-800 focus:border-brand-300 focus:outline-hidden focus:ring-3 focus:ring-brand-500/10 dark:border-gray-700 dark:bg-gray-900 dark:text-white/90',
            }),
            'occupation_type': forms.Select(attrs={
                'class': 'w-full rounded-lg border border-gray-300 bg-transparent px-4 py-2.5 text-sm text-gray-800 focus:border-brand-300 focus:outline-hidden focus:ring-3 focus:ring-brand-500/10 dark:border-gray-700 dark:bg-gray-900 dark:text-white/90',
            }),
            'company_name': forms.TextInput(attrs={
                'class': 'w-full rounded-lg border border-gray-300 bg-transparent px-4 py-2.5 text-sm text-gray-800 focus:border-brand-300 focus:outline-hidden focus:ring-3 focus:ring-brand-500/10 dark:border-gray-700 dark:bg-gray-900 dark:text-white/90',
                'placeholder': _('Company Name'),
            }),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['member_ref'].widget.attrs.update({'readonly': 'readonly'})


class AttendanceServiceForm(forms.ModelForm):
    class Meta:
        model = AttendanceService
        fields = [
            "service_date",
            "service_type",
            "preacher_name",
            "branch",
            "children_male_count",
            "children_female_count",
            "adults_male_count",
            "adults_female_count",
            "saved_male_count",
            "saved_female_count",
            "notes",
        ]
        widgets = {
            "service_type": forms.Select(
                attrs={
                    "class": "w-full rounded-lg border border-gray-300 bg-transparent px-4 py-2.5 text-sm text-gray-800 focus:border-brand-300 focus:outline-hidden focus:ring-3 focus:ring-brand-500/10 dark:border-gray-700 dark:bg-gray-900 dark:text-white/90",
                }
            ),
            "preacher_name": forms.TextInput(
                attrs={
                    "class": "w-full rounded-lg border border-gray-300 bg-transparent px-4 py-2.5 text-sm text-gray-800 focus:border-brand-300 focus:outline-hidden focus:ring-3 focus:ring-brand-500/10 dark:border-gray-700 dark:bg-gray-900 dark:text-white/90",
                    "placeholder": _("Preacher name"),
                }
            ),
            "service_date": forms.DateInput(
                attrs={
                    "type": "date",
                    "class": "w-full rounded-lg border border-gray-300 bg-transparent px-4 py-2.5 text-sm text-gray-800 focus:border-brand-300 focus:outline-hidden focus:ring-3 focus:ring-brand-500/10 dark:border-gray-700 dark:bg-gray-900 dark:text-white/90",
                }
            ),
            "branch": forms.Select(
                attrs={
                    "class": "w-full rounded-lg border border-gray-300 bg-transparent px-4 py-2.5 text-sm text-gray-800 focus:border-brand-300 focus:outline-hidden focus:ring-3 focus:ring-brand-500/10 dark:border-gray-700 dark:bg-gray-900 dark:text-white/90",
                }
            ),
            "children_male_count": forms.NumberInput(
                attrs={
                    "min": "0",
                    "class": "w-full rounded-lg border border-gray-300 bg-transparent px-4 py-2.5 text-sm text-gray-800 focus:border-brand-300 focus:outline-hidden focus:ring-3 focus:ring-brand-500/10 dark:border-gray-700 dark:bg-gray-900 dark:text-white/90",
                }
            ),
            "children_female_count": forms.NumberInput(
                attrs={
                    "min": "0",
                    "class": "w-full rounded-lg border border-gray-300 bg-transparent px-4 py-2.5 text-sm text-gray-800 focus:border-brand-300 focus:outline-hidden focus:ring-3 focus:ring-brand-500/10 dark:border-gray-700 dark:bg-gray-900 dark:text-white/90",
                }
            ),
            "adults_male_count": forms.NumberInput(
                attrs={
                    "min": "0",
                    "class": "w-full rounded-lg border border-gray-300 bg-transparent px-4 py-2.5 text-sm text-gray-800 focus:border-brand-300 focus:outline-hidden focus:ring-3 focus:ring-brand-500/10 dark:border-gray-700 dark:bg-gray-900 dark:text-white/90",
                }
            ),
            "adults_female_count": forms.NumberInput(
                attrs={
                    "min": "0",
                    "class": "w-full rounded-lg border border-gray-300 bg-transparent px-4 py-2.5 text-sm text-gray-800 focus:border-brand-300 focus:outline-hidden focus:ring-3 focus:ring-brand-500/10 dark:border-gray-700 dark:bg-gray-900 dark:text-white/90",
                }
            ),
            "saved_male_count": forms.NumberInput(
                attrs={
                    "min": "0",
                    "class": "w-full rounded-lg border border-gray-300 bg-transparent px-4 py-2.5 text-sm text-gray-800 focus:border-brand-300 focus:outline-hidden focus:ring-3 focus:ring-brand-500/10 dark:border-gray-700 dark:bg-gray-900 dark:text-white/90",
                }
            ),
            "saved_female_count": forms.NumberInput(
                attrs={
                    "min": "0",
                    "class": "w-full rounded-lg border border-gray-300 bg-transparent px-4 py-2.5 text-sm text-gray-800 focus:border-brand-300 focus:outline-hidden focus:ring-3 focus:ring-brand-500/10 dark:border-gray-700 dark:bg-gray-900 dark:text-white/90",
                }
            ),
            "notes": forms.Textarea(
                attrs={
                    "rows": 3,
                    "class": "w-full rounded-lg border border-gray-300 bg-transparent px-4 py-2.5 text-sm text-gray-800 focus:border-brand-300 focus:outline-hidden focus:ring-3 focus:ring-brand-500/10 dark:border-gray-700 dark:bg-gray-900 dark:text-white/90",
                    "placeholder": _("Optional notes"),
                }
            ),
        }


class AttendanceRecordForm(forms.ModelForm):
    class Meta:
        model = AttendanceRecord
        fields = ["member", "status", "check_in_time", "notes"]
        widgets = {
            "member": forms.Select(
                attrs={
                    "class": "w-full rounded-lg border border-gray-300 bg-transparent px-4 py-2.5 text-sm text-gray-800 focus:border-brand-300 focus:outline-hidden focus:ring-3 focus:ring-brand-500/10 dark:border-gray-700 dark:bg-gray-900 dark:text-white/90",
                }
            ),
            "status": forms.Select(
                attrs={
                    "class": "w-full rounded-lg border border-gray-300 bg-transparent px-4 py-2.5 text-sm text-gray-800 focus:border-brand-300 focus:outline-hidden focus:ring-3 focus:ring-brand-500/10 dark:border-gray-700 dark:bg-gray-900 dark:text-white/90",
                }
            ),
            "check_in_time": forms.DateTimeInput(
                attrs={
                    "type": "datetime-local",
                    "class": "w-full rounded-lg border border-gray-300 bg-transparent px-4 py-2.5 text-sm text-gray-800 focus:border-brand-300 focus:outline-hidden focus:ring-3 focus:ring-brand-500/10 dark:border-gray-700 dark:bg-gray-900 dark:text-white/90",
                }
            ),
            "notes": forms.Textarea(
                attrs={
                    "rows": 2,
                    "class": "w-full rounded-lg border border-gray-300 bg-transparent px-4 py-2.5 text-sm text-gray-800 focus:border-brand-300 focus:outline-hidden focus:ring-3 focus:ring-brand-500/10 dark:border-gray-700 dark:bg-gray-900 dark:text-white/90",
                    "placeholder": _("Optional notes"),
                }
            ),
        }
