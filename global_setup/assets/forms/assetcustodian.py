from crispy_forms.helper import FormHelper
from crispy_forms.layout import Layout, Fieldset, Row, Div, Column, \
    ButtonHolder, Button
from django import forms
from django.forms.models import modelformset_factory
from django.urls import reverse

from fixed_assets.reports.literals import NUMBER_OF_INLINE_FORMS
from main.models import Assetcustodian


class AssetcustodianForm(forms.ModelForm):
    class Meta:
        model = Assetcustodian
        fields = ('custodianid', 'title',)

    def __init__(self, *args, **kwargs):
        super(AssetcustodianForm, self).__init__(*args, **kwargs)
        self.helper = FormHelper()
        self.fields['custodianid'].widget.attrs['autocomplete'] = 'off'
        self.fields['title'].widget.attrs['autocomplete'] = 'off'
        self.helper.form_show_labels = False


AssetcustodianFormSet = modelformset_factory(Assetcustodian, form=AssetcustodianForm, fields=('custodianid', 'title',),
                                             extra=NUMBER_OF_INLINE_FORMS)


class AssetcustodianUpdateForm(forms.ModelForm):
    class Meta:
        model = Assetcustodian
        fields = '__all__'

    def __init__(self, *args, **kwargs):
        self.request = kwargs.pop("request")
        super(AssetcustodianUpdateForm, self).__init__(*args, **kwargs)
        self.helper = FormHelper(self)

        instance = getattr(self, 'instance', None)
        if instance and instance.pk:
            self.fields['custodianid'].widget.attrs['readonly'] = True

        self.fields['title'].widget.attrs['autocomplete'] = 'off'

        self.helper.use_custom_control = True
        self.helper.form_id = 'assetcustodian-update-form'
        self.helper.form_class = 'assetcustodian-update-form'
        self.helper.form_method = 'POST'
        self.helper.form_action = reverse('global_setup:fixed_assets:assetcustodian_update',
                                          kwargs={'pk': self.instance.autoref})
        self.helper.layout = Layout(
            Fieldset(
                '',
                Row(
                    Div(Column('custodianid', css_class="form-group mb-0"), css_class='col-md-12'),
                    Div(Column('title', css_class="form-group mb-0"), css_class='col-md-12'),
                )
            ),

            ButtonHolder(
                Button('btn-assetcustodian-update', 'Update', css_class='btn-blue',
                       css_id='btn-assetcustodian-update'),
                Button('close', 'Cancel', css_class='btn-danger btn-update-close',
                       css_id='btn-assetcustodian-update-close'),
                css_class='modal-footer',
            ),
        )
