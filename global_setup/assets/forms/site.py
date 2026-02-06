from crispy_forms.helper import FormHelper
from crispy_forms.layout import Layout, Fieldset, Row, Div, Column, \
    ButtonHolder, Button
from django import forms
from django.forms.models import inlineformset_factory
from django.urls import reverse

from main.models import Companyregion, Site

from fixed_assets.reports.literals import NUMBER_OF_INLINE_FORMS


class SiteForm(forms.ModelForm):
    class Meta:
        model = Site
        fields = ('siteid', 'sitedesc')

    def __init__(self, *args, **kwargs):
        super(SiteForm, self).__init__(*args, **kwargs)
        self.helper = FormHelper()

        self.fields['siteid'].widget.attrs['autocomplete'] = 'off'
        self.fields['sitedesc'].widget.attrs['autocomplete'] = 'off'
        self.helper.form_show_labels = False


SiteFormSet = inlineformset_factory(Companyregion,
                                    Site,
                                    form=SiteForm,
                                    fk_name='companyregion',
                                    can_delete=True,
                                    extra=NUMBER_OF_INLINE_FORMS
                                    )

class SiteUpdateForm(forms.ModelForm):
    class Meta:
        model = Site
        fields = '__all__'

    def __init__(self, *args, **kwargs):
        self.request = kwargs.pop("request")
        super(SiteUpdateForm, self).__init__(*args, **kwargs)
        self.helper = FormHelper(self)

        instance = getattr(self, 'instance', None)
        if instance and instance.pk:
            self.fields['siteid'].widget.attrs['readonly'] = True

        self.fields['companyregion'].widget.attrs['autocomplete'] = 'off'
        self.fields['companyregion'].widget.attrs['class'] = 'select2'
        self.fields['companyregion'].widget.attrs['id'] = 'id_region'
        self.fields['companyregion'].queryset = Companyregion.objects.filter(userregion__userid=self.request.user)

        self.helper.use_custom_control = True
        self.helper.form_id = 'site-update-form'
        self.helper.form_class = 'site-update-form'
        self.helper.form_method = 'POST'
        self.helper.form_action = reverse('global_setup:fixed_assets:site_update', kwargs={'pk': self.instance.autoref})
        self.helper.layout = Layout(
            Fieldset(
                '',
                Row(
                    Div(Column('siteid', css_class="form-group mb-0"), css_class='col-md-12'),
                    Div(Column('sitedesc', css_class="form-group mb-0"), css_class='col-md-12'),
                    Div(Column('companyregion', css_class="form-group mb-0"), css_class='col-md-12'),
                )
            ),

            ButtonHolder(
                Button('btn-site-update', 'Update', css_class='btn-blue',
                       css_id='btn-site-update'),
                Button('close', 'Cancel', css_class='btn-danger btn-update-close',
                       css_id='btn-site-update-close'),
                css_class='modal-footer',
            ),
        )
