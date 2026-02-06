from crispy_forms.helper import FormHelper
from crispy_forms.layout import Layout, Fieldset, Row, Div, Column, \
    ButtonHolder, Button
from django import forms
from django.forms import Select
from django.forms.models import inlineformset_factory
from django.urls import reverse
from main.models import Assetcategory, Usefulliferef

from fixed_assets.reports.literals import NUMBER_OF_INLINE_FORMS


class UsefulliferefForm(forms.ModelForm):
    class Meta:
        model = Usefulliferef
        fields = ('assetconditionref', 'extrayears')

    def __init__(self, *args, **kwargs):
        super(UsefulliferefForm, self).__init__(*args, **kwargs)

        self.fields['extrayears'].widget.attrs['autocomplete'] = 'off'

        self.fields['assetconditionref'].widget.attrs['width'] = "40%"
        self.fields['extrayears'].widget.attrs['width'] = "15%"
        self.fields['extrayears'].widget.attrs['class'] = "number"

        self.fields['assetconditionref'].widget.attrs['readonly'] = True

        self.helper = FormHelper()

        self.helper.form_show_labels = False


UsefulliferefFormSet = inlineformset_factory(Assetcategory,
                                             Usefulliferef,
                                             form=UsefulliferefForm,
                                             fk_name='assetcategory',
                                             # fields=('assetconditionref', 'extrayears'),
                                             can_delete=False,
                                             extra=0
                                             )


class UsefulliferefUpdateForm(forms.ModelForm):
    class Meta:
        model = Usefulliferef
        fields = '__all__'

    def __init__(self, *args, **kwargs):
        self.request = kwargs.pop("request")
        category_ref = kwargs.pop("category_ref")
        super(UsefulliferefUpdateForm, self).__init__(*args, **kwargs)
        self.helper = FormHelper(self)

        instance = getattr(self, 'instance', None)
        if instance and instance.pk:
            self.fields['assetconditionref'].widget.attrs['readonly'] = True

        self.fields['assetcategory'].widget.attrs['autocomplete'] = 'off'
        self.fields['assetconditionref'].widget.attrs['autocomplete'] = 'off'
        self.fields['extrayears'].widget.attrs['autocomplete'] = 'off'

        self.fields['assetcategory'].widget.attrs['class'] = 'select2'
        self.fields['assetcategory'].widget.attrs['id'] = 'id_assetcategory'
        self.fields['assetcategory'].widget = Select(choices=[(q.categoryid, q.category) for q in
                                                              Assetcategory.objects.filter(autoref=category_ref)])
        self.helper.use_custom_control = True
        self.helper.form_id = 'usefulliferef-update-form'
        self.helper.form_class = 'usefulliferef-update-form'
        self.helper.form_method = 'POST'
        self.helper.form_action = reverse('global_setup:fixed_assets:usefulliferef_update',
                                          kwargs={'pk': self.instance.autoref})
        self.helper.layout = Layout(
            Fieldset(
                '',
                Row(
                    Div(Column('assetcategory', css_class="form-group mb-0"), css_class='col-md-8'),
                    Div(Column('assetconditionref', css_class="form-group mb-0"), css_class='col-md-6'),
                    Div(Column('extrayears', css_class="form-group mb-0"), css_class='col-md-2'),
                )
            ),

            ButtonHolder(
                Button('btn-usefulliferef-update', 'Update', css_class='btn-blue',
                       css_id='btn-usefulliferef-update'),
                Button('close', 'Cancel', css_class='btn-danger btn-update-close',
                       css_id='btn-usefulliferef-update-close'),
                css_class='modal-footer',
            ),
        )
