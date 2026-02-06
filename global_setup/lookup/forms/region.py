from crispy_forms.helper import FormHelper
from crispy_forms.layout import Layout, Fieldset, Row, Div, Column, \
    ButtonHolder, Button
from django import forms
from django.forms import HiddenInput
from django.forms.models import modelformset_factory
from django.urls import reverse

from global_setup.models import Region


class RegionCreateForm(forms.ModelForm):
    class Meta:
        model = Region
        fields = '__all__'

    def __init__(self, *args, **kwargs):
        # self.request = kwargs.pop("request")
        super(RegionCreateForm, self).__init__(*args, **kwargs)
        self.helper = FormHelper(self)

        self.fields['region_ref'].widget.attrs['autocomplete'] = 'off'
        self.fields['name_lang1'].widget.attrs['autocomplete'] = 'off'
        self.fields['name_lang2'].widget.attrs['autocomplete'] = 'off'

        self.helper.use_custom_control = True
        self.helper.form_id = 'region-create-form'
        self.helper.form_class = 'region-create-form'
        self.helper.form_method = 'POST'
        self.helper.form_action = reverse('global_setup:lookup:region_create')
        self.helper.layout = Layout(
            Fieldset(
                '',
                Row(
                    Div(Column('region_ref', css_class="form-group mb-0"), css_class='col-md-4'),
                ),
                Row(
                    Div(Column('name_lang1', css_class="form-group mb-0"), css_class='col-md-8')
                ),
                Row(
                    Div(Column('name_lang2', css_class="form-group mb-0"), css_class='col-md-0'),
                )
            ),

            ButtonHolder(
                Button('btn-region-save', 'Save', css_class='btn-blue',
                       css_id='btn-region-save'),
                Button('btn-region-create-close', 'Cancel',
                       css_class='btn-danger btn-create-close',
                       css_id='btn-region-create-close'),
                css_class='modal-footer',
            ),
        )


class RegionUpdateForm(forms.ModelForm):
    class Meta:
        model = Region
        fields = '__all__'

    def __init__(self, *args, **kwargs):
        self.request = kwargs.pop("request")
        super(RegionUpdateForm, self).__init__(*args, **kwargs)
        self.helper = FormHelper(self)

        instance = getattr(self, 'instance', None)

        self.fields['region_ref'].widget.attrs['autocomplete'] = 'off'
        self.fields['name_lang1'].widget.attrs['autocomplete'] = 'off'
        self.fields['name_lang2'].widget.attrs['autocomplete'] = 'off'

        self.helper.use_custom_control = True
        self.helper.form_id = 'region-update-form'
        self.helper.form_class = 'region-update-form'
        self.helper.form_method = 'POST'
        self.helper.form_action = reverse('global_setup:lookup:region_update',
                                          kwargs={'pk': self.instance.pk})
        self.helper.layout = Layout(
            Fieldset(
                '',
                Row(
                    Div(Column('region_ref', css_class="form-group mb-0"), css_class='col-md-12')
                ),Row(
                    Div(Column('name_lang1', css_class="form-group mb-0"), css_class='col-md-12')
                ),
                Row(
                    Div(Column('name_lang2', css_class="form-group mb-0"), css_class='col-md-6'),
                )
            ),

            ButtonHolder(
                Button('btn-region-update', 'Update', css_class='btn-blue',
                       css_id='btn-region-update'),
                Button('close', 'Cancel', css_class='btn-danger btn-update-close',
                       css_id='btn-region-update-close'),
                css_class='modal-footer',
            ),
        )


class RegionForm(forms.ModelForm):
    class Meta:
        model = Region
        fields = ('region_ref','name_lang1', 'name_lang2')

    def __init__(self, *args, **kwargs):
        super(RegionForm, self).__init__(*args, **kwargs)

        self.helper = FormHelper()
        self.fields['region_ref'].widget.attrs['autocomplete'] = 'off'
        self.fields['name_lang1'].widget.attrs['autocomplete'] = 'off'
        self.fields['name_lang2'].widget.attrs['autocomplete'] = 'off'
        self.helper.form_show_labels = False
        self.helper.layout = Layout(
            Fieldset(
                '',
                Row(
                    Div(Column('region_ref', css_class="form-group mb-0"), css_class='col-md-8')
                ),Row(
                    Div(Column('name_lang1', css_class="form-group mb-0"), css_class='col-md-8')
                ),
                Row(
                    Div(Column('name_lang2', css_class="form-group mb-0"), css_class='col-md-6'),
                )
            ),
        )


RegionFormSet = modelformset_factory(Region,
                                     form=RegionForm,
                                     extra=1)
