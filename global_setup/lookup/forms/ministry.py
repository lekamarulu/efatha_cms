from crispy_forms.helper import FormHelper
from crispy_forms.layout import Layout, Fieldset, Row, Div, Column, \
    ButtonHolder, Button
from django import forms
from django.forms import HiddenInput
from django.forms.models import modelformset_factory
from django.urls import reverse

from global_setup.models import Ministry


class MinistryCreateForm(forms.ModelForm):
    class Meta:
        model = Ministry
        fields = '__all__'

    def __init__(self, *args, **kwargs):
        # self.request = kwargs.pop("request")
        super(MinistryCreateForm, self).__init__(*args, **kwargs)
        self.helper = FormHelper(self)

        self.fields['name_lang1'].widget.attrs['autocomplete'] = 'off'
        self.fields['name_lang2'].widget.attrs['autocomplete'] = 'off'

        self.helper.use_custom_control = True
        self.helper.form_id = 'ministry-create-form'
        self.helper.form_class = 'ministry-create-form'
        self.helper.form_method = 'POST'
        self.helper.form_action = reverse('global_setup:lookup:ministry_create')
        self.helper.layout = Layout(
            Fieldset(
                '',
                Row(
                    Div(Column('name_lang1', css_class="form-group mb-0"), css_class='col-md-8')
                ),
                Row(
                    Div(Column('name_lang2', css_class="form-group mb-0"), css_class='col-md-8'),
                )
            ),

            ButtonHolder(
                Button('btn-ministry-save', 'Save', css_class='btn-blue',
                       css_id='btn-ministry-save'),
                Button('btn-ministry-create-close', 'Cancel',
                       css_class='btn-danger btn-create-close',
                       css_id='btn-ministry-create-close'),
                css_class='modal-footer',
            ),
        )


class MinistryUpdateForm(forms.ModelForm):
    class Meta:
        model = Ministry
        fields = '__all__'

    def __init__(self, *args, **kwargs):
        self.request = kwargs.pop("request")
        super(MinistryUpdateForm, self).__init__(*args, **kwargs)
        self.helper = FormHelper(self)

        instance = getattr(self, 'instance', None)

        self.fields['name_lang1'].widget.attrs['autocomplete'] = 'off'
        self.fields['name_lang2'].widget.attrs['autocomplete'] = 'off'

        self.helper.use_custom_control = True
        self.helper.form_id = 'ministry-update-form'
        self.helper.form_class = 'ministry-update-form'
        self.helper.form_method = 'POST'
        self.helper.form_action = reverse('global_setup:lookup:ministry_update',
                                          kwargs={'pk': self.instance.pk})
        self.helper.layout = Layout(
            Fieldset(
                '',
                Row(
                    Div(Column('name_lang1', css_class="form-group mb-0"), css_class='col-md-8')
                ),
                Row(
                    Div(Column('name_lang2', css_class="form-group mb-0"), css_class='col-md-8'),
                )
            ),

            ButtonHolder(
                Button('btn-ministry-update', 'Update', css_class='btn-blue',
                       css_id='btn-ministry-update'),
                Button('close', 'Cancel', css_class='btn-danger btn-update-close',
                       css_id='btn-ministry-update-close'),
                css_class='modal-footer',
            ),
        )


class MinistryForm(forms.ModelForm):
    class Meta:
        model = Ministry
        fields = ('name_lang1', 'name_lang2')

    def __init__(self, *args, **kwargs):
        super(MinistryForm, self).__init__(*args, **kwargs)

        self.helper = FormHelper()
        self.fields['name_lang1'].widget.attrs['autocomplete'] = 'off'
        self.fields['name_lang2'].widget.attrs['autocomplete'] = 'off'
        self.helper.form_show_labels = False
        self.helper.layout = Layout(
            Fieldset(
                '',
                Row(
                    Div(Column('name_lang1', css_class="form-group mb-0"), css_class='col-md-8')
                ),
                Row(
                    Div(Column('name_lang2', css_class="form-group mb-0"), css_class='col-md-8'),
                )
            ),
        )


MinistryFormSet = modelformset_factory(Ministry,
                                     form=MinistryForm,
                                     extra=1)
