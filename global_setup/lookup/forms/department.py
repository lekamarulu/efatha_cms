from crispy_forms.helper import FormHelper
from crispy_forms.layout import Layout, Fieldset, Row, Div, Column, \
    ButtonHolder, Button
from django import forms
from django.forms import HiddenInput
from django.forms.models import modelformset_factory
from django.urls import reverse

from global_setup.models import Department


class DepartmentCreateForm(forms.ModelForm):
    class Meta:
        model = Department
        fields = '__all__'

    def __init__(self, *args, **kwargs):
        # self.request = kwargs.pop("request")
        super(DepartmentCreateForm, self).__init__(*args, **kwargs)
        self.helper = FormHelper(self)

        self.fields['department_ref'].widget.attrs['autocomplete'] = 'off'
        self.fields['name_lang1'].widget.attrs['autocomplete'] = 'off'
        self.fields['name_lang2'].widget.attrs['autocomplete'] = 'off'

        self.helper.use_custom_control = True
        self.helper.form_id = 'department-create-form'
        self.helper.form_class = 'department-create-form'
        self.helper.form_method = 'POST'
        self.helper.form_action = reverse('global_setup:lookup:department_create')
        self.helper.layout = Layout(
            Fieldset(
                '',
                Row(
                    Div(Column('department_ref', css_class="form-group mb-0"), css_class='col-md-4'),
                ),
                Row(
                    Div(Column('name_lang1', css_class="form-group mb-0"), css_class='col-md-8')
                ),
                Row(
                    Div(Column('name_lang2', css_class="form-group mb-0"), css_class='col-md-8'),
                )
            ),

            ButtonHolder(
                Button('btn-department-save', 'Save', css_class='btn-blue',
                       css_id='btn-department-save'),
                Button('btn-department-create-close', 'Cancel',
                       css_class='btn-danger btn-create-close',
                       css_id='btn-department-create-close'),
                css_class='modal-footer',
            ),
        )


class DepartmentUpdateForm(forms.ModelForm):
    class Meta:
        model = Department
        fields = '__all__'

    def __init__(self, *args, **kwargs):
        self.request = kwargs.pop("request")
        super(DepartmentUpdateForm, self).__init__(*args, **kwargs)
        self.helper = FormHelper(self)

        instance = getattr(self, 'instance', None)

        self.fields['department_ref'].widget.attrs['autocomplete'] = 'off'
        self.fields['name_lang1'].widget.attrs['autocomplete'] = 'off'
        self.fields['name_lang2'].widget.attrs['autocomplete'] = 'off'

        self.helper.use_custom_control = True
        self.helper.form_id = 'department-update-form'
        self.helper.form_class = 'department-update-form'
        self.helper.form_method = 'POST'
        self.helper.form_action = reverse('global_setup:lookup:department_update',
                                          kwargs={'pk': self.instance.pk})
        self.helper.layout = Layout(
            Fieldset(
                '',
                Row(
                    Div(Column('department_ref', css_class="form-group mb-0"), css_class='col-md-12')
                ),Row(
                    Div(Column('name_lang1', css_class="form-group mb-0"), css_class='col-md-12')
                ),
                Row(
                    Div(Column('name_lang2', css_class="form-group mb-0"), css_class='col-md-6'),
                )
            ),

            ButtonHolder(
                Button('btn-department-update', 'Update', css_class='btn-blue',
                       css_id='btn-department-update'),
                Button('close', 'Cancel', css_class='btn-danger btn-update-close',
                       css_id='btn-department-update-close'),
                css_class='modal-footer',
            ),
        )


class DepartmentForm(forms.ModelForm):
    class Meta:
        model = Department
        fields = ('department_ref','name_lang1', 'name_lang2')

    def __init__(self, *args, **kwargs):
        super(DepartmentForm, self).__init__(*args, **kwargs)

        self.helper = FormHelper()
        self.fields['department_ref'].widget.attrs['autocomplete'] = 'off'
        self.fields['name_lang1'].widget.attrs['autocomplete'] = 'off'
        self.fields['name_lang2'].widget.attrs['autocomplete'] = 'off'
        self.helper.form_show_labels = False
        self.helper.layout = Layout(
            Fieldset(
                '',
                Row(
                    Div(Column('department_ref', css_class="form-group mb-0"), css_class='col-md-8')
                ),Row(
                    Div(Column('name_lang1', css_class="form-group mb-0"), css_class='col-md-8')
                ),
                Row(
                    Div(Column('name_lang2', css_class="form-group mb-0"), css_class='col-md-6'),
                )
            ),
        )


DepartmentFormSet = modelformset_factory(Department,
                                     form=DepartmentForm,
                                     extra=1)
