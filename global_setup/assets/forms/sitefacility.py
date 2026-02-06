from crispy_forms.helper import FormHelper
from crispy_forms.layout import Layout, Fieldset, Row, Div, Column, \
    ButtonHolder, Button
from django import forms
from django.forms import Select, HiddenInput

from django.forms.models import inlineformset_factory
from django.urls import reverse

from fixed_assets.reports.literals import NUMBER_OF_INLINE_FORMS
from main.models import Site, Sitefacility, Sitelocation, Facilitytype, Assetcustodian


class SitefacilityFormHelper(FormHelper):
    def __init__(self, *args, **kwargs):
        super(SitefacilityFormHelper, self).__init__(*args, **kwargs)
        self.layout = Layout(
            'facilityid',
            'facilitydesc',
            'facilitytype',
            'assetcustodian',
        )

        self.template = 'bootstrap/table_inline_formset.html'


class SitefacilityForm(forms.ModelForm):
    class Meta:
        model = Sitefacility
        fields = ('facilityid', 'facilitydesc', 'facilitytype', 'assetcustodian', 'site')
        # fields = ('facilityid', 'facilitydesc', 'facilitytype', 'assetcustodian')

    def __init__(self, *args, **kwargs):
        site_ref = kwargs.pop('site_ref', None)
        # location_ref = kwargs.pop('location_ref', None)
        super(SitefacilityForm, self).__init__(*args, **kwargs)
        self.helper = FormHelper()

        self.fields['site'].widget = Select(choices=[(q.siteid, q.sitedesc) for q in
                                                     Site.objects.filter(autoref=site_ref)])

        self.fields['facilityid'].widget.attrs['autocomplete'] = 'off'
        self.fields['facilitydesc'].widget.attrs['autocomplete'] = 'off'
        self.fields['facilitytype'].widget.attrs['autocomplete'] = 'off'
        self.fields['assetcustodian'].widget.attrs['autocomplete'] = 'off'
        self.fields['site'].widget.attrs['autocomplete'] = 'off'

        self.fields['site'].widget.attrs['class'] = 'sitefacility_site_id'

        self.helper.form_show_labels = False


SitefacilityFormSet = inlineformset_factory(Sitelocation,
                                            Sitefacility,
                                            form=SitefacilityForm,
                                            fk_name='sitelocation',
                                            extra=NUMBER_OF_INLINE_FORMS
                                            )


class SitefacilityUpdateForm(forms.ModelForm):
    class Meta:
        model = Sitefacility
        fields = '__all__'

    def __init__(self, *args, **kwargs):
        self.request = kwargs.pop("request")
        site_ref = kwargs.pop('site_ref')
        location_ref = kwargs.pop('location_ref')
        super(SitefacilityUpdateForm, self).__init__(*args, **kwargs)
        self.helper = FormHelper(self)

        instance = getattr(self, 'instance', None)
        if instance and instance.pk:
            self.fields['site'].widget.attrs['readonly'] = True
            self.fields['sitelocation'].widget.attrs['readonly'] = True
            self.fields['facilitytype'].widget.attrs['readonly'] = True
            self.fields['facilityid'].widget.attrs['readonly'] = True

            self.fields['site'].widget.attrs['autocomplete'] = 'off'
            self.fields['sitelocation'].widget.attrs['autocomplete'] = 'off'
            self.fields['facilityid'].widget.attrs['autocomplete'] = 'off'
            self.fields['facilitydesc'].widget.attrs['autocomplete'] = 'off'
            self.fields['facilitytype'].widget.attrs['autocomplete'] = 'off'
            self.fields['assetcustodian'].widget.attrs['autocomplete'] = 'off'

            self.fields['site'].widget.attrs['class'] = 'select2'
            self.fields['site'].widget.attrs['id'] = 'id_site'
            self.fields['site'].widget = Select(choices=[(q.siteid, q.sitedesc) for q in
                                                         Site.objects.filter(autoref=site_ref)])

            self.fields['sitelocation'].widget = Select(choices=[(q.locationid, q.locationdesc) for q in
                                                                 Sitelocation.objects.filter(site__autoref=site_ref,
                                                                                             autoref=location_ref)])

            self.fields['facilitytype'].widget.attrs['class'] = 'select2'
            self.fields['facilitytype'].widget.attrs['id'] = 'id_facilitytype'
            self.fields['facilitytype'].queryset = Facilitytype.objects.all()

            self.fields['assetcustodian'].widget.attrs['class'] = 'select2'
            self.fields['assetcustodian'].widget.attrs['id'] = 'id_custodian'
            self.fields['assetcustodian'].queryset = Assetcustodian.objects.all()

            self.helper.use_custom_control = True
            self.helper.form_id = 'sitefacility-update-form'
            self.helper.form_class = 'sitefacility-update-form'
            self.helper.form_method = 'POST'
            self.helper.form_action = reverse('global_setup:fixed_assets:sitefacility_update',
                                              kwargs={'pk': self.instance.autoref})
            self.helper.layout = Layout(
                Fieldset(
                    '',
                    Row(
                        Div(Column('site', css_class="form-group mb-0"), css_class='col-md-6'),
                        Div(Column('sitelocation', css_class="form-group mb-0"), css_class='col-md-6'),
                    ),
                    Row(
                        Div(Column('facilitytype', css_class="form-group mb-0"), css_class='col-md-3'),
                        Div(Column('assetcustodian', css_class="form-group mb-0"), css_class='col-md-3'),
                        Div(Column('facilityid', css_class="form-group mb-0"), css_class='col-md-2'),
                        Div(Column('facilitydesc', css_class="form-group mb-0"), css_class='col-md-4'),
                    )
                ),

                ButtonHolder(
                    Button('btn-sitefacility-update', 'Update', css_class='btn-blue',
                           css_id='btn-sitefacility-update'),
                    Button('btn-sitefacility-update-close', 'Cancel', css_class='btn-danger btn-update-close',
                           css_id='btn-sitefacility-update-close'),
                    css_class='modal-footer',
                ),
            )

            if 'site' in self.data:
                try:
                    siteid = self.data.get('site')
                    self.fields['sitelocation'].choices = [(z.locationid, z.locationdesc) for z in
                                                           Sitelocation.objects.filter(site=siteid)],

                except (ValueError, TypeError):
                    pass  # invalid input from the client; ignore and fallback to empty subcategory queryset
