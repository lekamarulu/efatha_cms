from crispy_forms.helper import FormHelper
from crispy_forms.layout import Layout, Fieldset, Row, Div, Column, \
    ButtonHolder, Button
from django import forms
from django.forms import HiddenInput
from django.forms.models import modelformset_factory
from django.urls import reverse

from global_setup.models import Membershiplevel


class MembershiplevelCreateForm(forms.ModelForm):
    class Meta:
        model = Membershiplevel
        fields = '__all__'

    def __init__(self, *args, **kwargs):
        # self.request = kwargs.pop("request")
        super(MembershiplevelCreateForm, self).__init__(*args, **kwargs)
        self.helper = FormHelper(self)

        self.fields['name_lang1'].widget.attrs['autocomplete'] = 'off'
        self.fields['name_lang2'].widget.attrs['autocomplete'] = 'off'

        self.helper.use_custom_control = True
        self.helper.form_id = 'membershiplevel-create-form'
        self.helper.form_class = 'membershiplevel-create-form'
        self.helper.form_method = 'POST'
        self.helper.form_action = reverse('global_setup:lookup:membershiplevel_create')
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
                Button('btn-membershiplevel-save', 'Save', css_class='btn-blue',
                       css_id='btn-membershiplevel-save'),
                Button('btn-membershiplevel-create-close', 'Cancel',
                       css_class='btn-danger btn-create-close',
                       css_id='btn-membershiplevel-create-close'),
                css_class='modal-footer',
            ),
        )


class MembershiplevelUpdateForm(forms.ModelForm):
    class Meta:
        model = Membershiplevel
        fields = '__all__'

    def __init__(self, *args, **kwargs):
        self.request = kwargs.pop("request")
        super(MembershiplevelUpdateForm, self).__init__(*args, **kwargs)
        self.helper = FormHelper(self)

        instance = getattr(self, 'instance', None)

        self.fields['name_lang1'].widget.attrs['autocomplete'] = 'off'
        self.fields['name_lang2'].widget.attrs['autocomplete'] = 'off'

        self.helper.use_custom_control = True
        self.helper.form_id = 'membershiplevel-update-form'
        self.helper.form_class = 'membershiplevel-update-form'
        self.helper.form_method = 'POST'
        self.helper.form_action = reverse('global_setup:lookup:membershiplevel_update',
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
                Button('btn-membershiplevel-update', 'Update', css_class='btn-blue',
                       css_id='btn-membershiplevel-update'),
                Button('close', 'Cancel', css_class='btn-danger btn-update-close',
                       css_id='btn-membershiplevel-update-close'),
                css_class='modal-footer',
            ),
        )


class MembershiplevelForm(forms.ModelForm):
    class Meta:
        model = Membershiplevel
        fields = ('name_lang1', 'name_lang2')

    def __init__(self, *args, **kwargs):
        super(MembershiplevelForm, self).__init__(*args, **kwargs)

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


MembershiplevelFormSet = modelformset_factory(Membershiplevel,
                                     form=MembershiplevelForm,
                                     extra=1)
