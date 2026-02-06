

from django import forms
from django.urls import reverse
from crispy_forms.helper import FormHelper
from crispy_forms.layout import Layout, Fieldset, Row, Column, Div, ButtonHolder, Button

from global_setup.models import Branchcell,Branch


class BranchcellCreateForm(forms.ModelForm):
    photo_file = forms.ImageField(required=False)

    class Meta:
        model = Branchcell
        fields = '__all__'

    def __init__(self, *args, **kwargs):
        super(BranchcellCreateForm, self).__init__(*args, **kwargs)

        self.helper = FormHelper(self)

        # Field attributes
        self.fields['name_lang1'].widget.attrs['autocomplete'] = 'off'

        self.helper.use_custom_control = True
        self.helper.form_id = 'branchcell-create-form'
        self.helper.form_class = 'branchcell-create-form'
        self.helper.form_method = 'POST'
        self.helper.form_action = reverse('global_setup:lookup:branchcell_create')

        self.helper.layout = Layout(
            Fieldset(
                '',
                Row(
                    Div(Column('branch'), css_class='col-md-4'),
                    Div(Column('branch_ref'), css_class='col-md-4'),
                ),
                Row(
                    Div(Column('name_lang1'), css_class='col-md-6'),
                ),
            ),

            ButtonHolder(
                Button(
                    'btn-branchcell-save',
                    'Save',
                    css_class='btn-blue',
                    css_id='btn-branchcell-save'
                ),
                Button(
                    'btn-branchcell-create-close',
                    'Cancel',
                    css_class='btn-danger btn-create-close',
                    css_id='btn-branchcell-create-close'
                ),
                css_class='modal-footer',
            ),
        )
        
        
class BranchcellUpdateForm(forms.ModelForm):
    class Meta:
        model = Branchcell
        fields = [
            'name_lang1',
            'branch',
            'branch_ref',
        ]

    def __init__(self, *args, **kwargs):
        self.request = kwargs.pop("request", None)
        super(BranchcellUpdateForm, self).__init__(*args, **kwargs)

        self.helper = FormHelper(self)

        self.fields['branch'].widget.attrs['autocomplete'] = 'off'
        self.fields['branch_ref'].widget.attrs['autocomplete'] = 'off'
        self.fields['name_lang1'].widget.attrs['autocomplete'] = 'off'

        self.helper.use_custom_control = True
        self.helper.form_id = 'branchcell-update-form'
        self.helper.form_class = 'branchcell-update-form'
        self.helper.form_method = 'POST'
        self.helper.form_action = reverse(
            'global_setup:lookup:branchcell_update',
            kwargs={'pk': self.instance.pk}
        )

        self.helper.layout = Layout(
            Fieldset(
                '',
                Row(
                    Div(Column('branch'), css_class='col-md-4'),
                    Div(Column('branch_ref'), css_class='col-md-4'),
                ),
                Row(
                    Div(Column('name_lang1'), css_class='col-md-6'),
                ),
            ),

            ButtonHolder(
                Button(
                    'btn-branchcell-update',
                    'Update',
                    css_class='btn-blue',
                    css_id='btn-branchcell-update'
                ),
                Button(
                    'btn-branchcell-update-close',
                    'Cancel',
                    css_class='btn-danger btn-update-close',
                    css_id='btn-branchcell-update-close'
                ),
                css_class='modal-footer',
            ),
        )
