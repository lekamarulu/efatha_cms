from crispy_forms.helper import FormHelper
from crispy_forms.layout import Layout, Fieldset, Row, Div, Column, \
    ButtonHolder, Button
from django import forms
from django.forms.models import modelformset_factory
from django.urls import reverse

from main.models import Assetmodel

from fixed_assets.reports.literals import NUMBER_OF_INLINE_FORMS


class AssetmodelForm(forms.ModelForm):
    class Meta:
        model = Assetmodel
        fields = ('model',)

    def __init__(self, *args, **kwargs):
        super(AssetmodelForm, self).__init__(*args, **kwargs)
        self.helper = FormHelper()
        self.fields['model'].widget.attrs['autocomplete'] = 'off'
        self.helper.form_show_labels = False


AssetmodelFormSet = modelformset_factory(Assetmodel, form=AssetmodelForm, fields=('model',),
                                             extra=1)


class AssetmodelUpdateForm(forms.ModelForm):
    class Meta:
        model = Assetmodel
        fields = '__all__'

    def __init__(self, *args, **kwargs):
        self.request = kwargs.pop("request")
        super(AssetmodelUpdateForm, self).__init__(*args, **kwargs)
        self.helper = FormHelper(self)

        instance = getattr(self, 'instance', None)
        if instance and instance.pk:
            self.fields['model'].widget.attrs['readonly'] = True

        self.fields['model'].widget.attrs['autocomplete'] = 'off'

        self.helper.use_custom_control = True
        self.helper.form_id = 'assetmodel-update-form'
        self.helper.form_class = 'assetmodel-update-form'
        self.helper.form_method = 'POST'
        self.helper.form_action = reverse('global_setup:fixed_assets:assetmodel_update',
                                          kwargs={'pk': self.instance.autoref})
        self.helper.layout = Layout(
            Fieldset(
                '',
                Row(
                    Div(Column('model', css_class="form-group mb-0"), css_class='col-md-12'),
                )
            ),

            ButtonHolder(
                Button('btn-assetmodel-update', 'Update', css_class='btn-blue',
                       css_id='btn-assetmodel-update'),
                Button('close', 'Cancel', css_class='btn-danger btn-update-close',
                       css_id='btn-assetmodel-update-close'),
                css_class='modal-footer',
            ),
        )
