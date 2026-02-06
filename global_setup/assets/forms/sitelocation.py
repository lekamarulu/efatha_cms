from crispy_forms.helper import FormHelper
from crispy_forms.layout import Layout, Fieldset, Row, Div, Column, \
    ButtonHolder, Button
from django import forms
from django.forms.models import inlineformset_factory
from django.urls import reverse
from django.forms import Select, HiddenInput

from fixed_assets.reports.literals import NUMBER_OF_INLINE_FORMS
from main.models import Site, Sitelocation


class SitelocationForm(forms.ModelForm):
    class Meta:
        model = Sitelocation
        fields = ('locationid', 'locationdesc')

    def __init__(self, *args, **kwargs):
        super(SitelocationForm, self).__init__(*args, **kwargs)
        self.helper = FormHelper()
        self.fields['locationid'].widget.attrs['autocomplete'] = 'off'
        self.fields['locationdesc'].widget.attrs['autocomplete'] = 'off'

        self.helper.form_show_labels = False


SitelocationFormSet = inlineformset_factory(Site,
                                            Sitelocation,
                                            form=SitelocationForm,
                                            fk_name='site',
                                            fields=('locationid', 'locationdesc'),
                                            extra=NUMBER_OF_INLINE_FORMS
                                            )


class SitelocationUpdateForm(forms.ModelForm):
    class Meta:
        model = Sitelocation
        fields = '__all__'
        # exclude = ['locationid']

    def __init__(self, *args, **kwargs):
        self.request = kwargs.pop('request')
        site_ref = kwargs.pop('site_ref')
        super(SitelocationUpdateForm, self).__init__(*args, **kwargs)
        self.helper = FormHelper(self)

        instance = getattr(self, 'instance', None)
        if instance and instance.pk:
            self.fields['site'].widget.attrs['readonly'] = True
            self.fields['locationid'].widget.attrs['readonly'] = True

        self.fields['site'].widget.attrs['autocomplete'] = 'off'
        # self.fields['locationid'].widget.attrs['autocomplete'] = 'off'
        self.fields['locationdesc'].widget.attrs['autocomplete'] = 'off'

        self.fields['site'].widget.attrs['class'] = 'select2'
        self.fields['site'].widget.attrs['id'] = 'id_site'
        self.fields['site'].widget = Select(choices=[(q.siteid, q.sitedesc) for q in
                                                     Site.objects.filter(autoref=site_ref)])

        self.helper.use_custom_control = True
        self.helper.form_id = 'sitelocation-update-form'
        self.helper.form_class = 'sitelocation-update-form'
        self.helper.form_method = 'POST'
        self.helper.form_action = reverse('global_setup:fixed_assets:sitelocation_update',
                                          kwargs={'pk': self.instance.autoref})
        self.helper.layout = Layout(
            Fieldset(
                '',
                Row(
                    Div(Column('site', css_class="form-group mb-0"), css_class='col-md-12'),
                    Div(Column('locationid', css_class="form-group mb-0"), css_class='col-md-12'),
                    Div(Column('locationdesc', css_class="form-group mb-0"), css_class='col-md-12'),
                )
            ),

            ButtonHolder(
                Button('btn-sitelocation-update', 'Update', css_class='btn-blue',
                       css_id='btn-sitelocation-update'),
                Button('close', 'Cancel', css_class='btn-danger btn-update-close',
                       css_id='btn-sitelocation-update-close'),
                css_class='modal-footer',
            ),
        )
