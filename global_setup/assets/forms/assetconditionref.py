from crispy_forms.helper import FormHelper
from crispy_forms.layout import Layout, Fieldset, Row, Div, Column, \
    ButtonHolder, Button
from django import forms
from django.forms.models import modelformset_factory
from django.urls import reverse

from main.models import Assetconditionref

from fixed_assets.reports.literals import NUMBER_OF_INLINE_FORMS


class AssetconditionrefForm(forms.ModelForm):
    class Meta:
        model = Assetconditionref
        fields = ('condition',)

    def __init__(self, *args, **kwargs):
        super(AssetconditionrefForm, self).__init__(*args, **kwargs)
        self.helper = FormHelper()
        self.fields['condition'].widget.attrs['autocomplete'] = 'off'
        self.helper.form_show_labels = False


AssetconditionrefFormSet = modelformset_factory(Assetconditionref, form=AssetconditionrefForm, fields=('condition',),
                                                extra=1)


class AssetconditionrefUpdateForm(forms.ModelForm):
    class Meta:
        model = Assetconditionref
        fields = '__all__'

    def __init__(self, *args, **kwargs):
        self.request = kwargs.pop("request")
        super(AssetconditionrefUpdateForm, self).__init__(*args, **kwargs)
        self.helper = FormHelper(self)

        instance = getattr(self, 'instance', None)
        if instance and instance.pk:
            self.fields['condition'].widget.attrs['readonly'] = True

        self.fields['condition'].widget.attrs['autocomplete'] = 'off'

        self.helper.use_custom_control = True
        self.helper.form_id = 'assetconditionref-update-form'
        self.helper.form_class = 'assetconditionref-update-form'
        self.helper.form_method = 'POST'
        self.helper.form_action = reverse('global_setup:fixed_assets:assetconditionref_update',
                                          kwargs={'pk': self.instance.autoref})
        self.helper.layout = Layout(
            Fieldset(
                '',
                Row(
                    Div(Column('condition', css_class="form-group mb-0"), css_class='col-md-12'),
                )
            ),

            ButtonHolder(
                Button('btn-assetconditionref-update', 'Update', css_class='btn-blue',
                       css_id='btn-assetconditionref-update'),
                Button('close', 'Cancel', css_class='btn-danger btn-update-close',
                       css_id='btn-assetconditionref-update-close'),
                css_class='modal-footer',
            ),
        )
