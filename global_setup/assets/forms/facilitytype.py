from crispy_forms.helper import FormHelper
from crispy_forms.layout import Layout, Fieldset, Row, Div, Column, \
    ButtonHolder, Button
from django import forms
from django.forms.models import modelformset_factory
from django.urls import reverse

from main.models import Facilitytype

from fixed_assets.reports.literals import NUMBER_OF_INLINE_FORMS


class FacilitytypeForm(forms.ModelForm):
    class Meta:
        model = Facilitytype
        fields = ('facilitytype',)

    def __init__(self, *args, **kwargs):
        super(FacilitytypeForm, self).__init__(*args, **kwargs)
        self.helper = FormHelper()
        self.fields['facilitytype'].widget.attrs['autocomplete'] = 'off'
        self.helper.form_show_labels = False


FacilitytypeFormSet = modelformset_factory(Facilitytype, form=FacilitytypeForm, fields=('facilitytype',),
                                             extra=1)


class FacilitytypeUpdateForm(forms.ModelForm):
    class Meta:
        model = Facilitytype
        fields = '__all__'

    def __init__(self, *args, **kwargs):
        self.request = kwargs.pop("request")
        super(FacilitytypeUpdateForm, self).__init__(*args, **kwargs)
        self.helper = FormHelper(self)

        instance = getattr(self, 'instance', None)
        if instance and instance.pk:
            self.fields['facilitytype'].widget.attrs['readonly'] = True

        self.fields['facilitytype'].widget.attrs['autocomplete'] = 'off'

        self.helper.use_custom_control = True
        self.helper.form_id = 'facilitytype-update-form'
        self.helper.form_class = 'facilitytype-update-form'
        self.helper.form_method = 'POST'
        self.helper.form_action = reverse('global_setup:fixed_assets:facilitytype_update',
                                          kwargs={'pk': self.instance.autoref})
        self.helper.layout = Layout(
            Fieldset(
                '',
                Row(
                    Div(Column('facilitytype', css_class="form-group mb-0"), css_class='col-md-12'),
                )
            ),

            ButtonHolder(
                Button('btn-facilitytype-update', 'Update', css_class='btn-blue',
                       css_id='btn-facilitytype-update'),
                Button('close', 'Cancel', css_class='btn-danger btn-update-close',
                       css_id='btn-facilitytype-update-close'),
                css_class='modal-footer',
            ),
        )
