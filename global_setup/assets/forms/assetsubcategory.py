from crispy_forms.helper import FormHelper
from crispy_forms.layout import Layout, Fieldset, Row, Div, Column, \
    ButtonHolder, Button
from django import forms
from django.forms import Select
from django.forms.models import inlineformset_factory
from django.urls import reverse
from main.models import Assetcategory, Assetsubcategory

from fixed_assets.reports.literals import NUMBER_OF_INLINE_FORMS


class AssetsubcategoryForm(forms.ModelForm):
    class Meta:
        model = Assetsubcategory
        fields = ('subcategoryid', 'subcategorydesc')

    def __init__(self, *args, **kwargs):
        super(AssetsubcategoryForm, self).__init__(*args, **kwargs)
        self.helper = FormHelper()
        self.fields['subcategoryid'].widget.attrs['autocomplete'] = 'off'
        self.fields['subcategorydesc'].widget.attrs['autocomplete'] = 'off'
        self.helper.form_show_labels = False


AssetsubcategoryFormSet = inlineformset_factory(Assetcategory,
                                                Assetsubcategory,
                                                form=AssetsubcategoryForm,
                                                fk_name='assetcategory',
                                                fields=('subcategoryid', 'subcategorydesc'),
                                                can_delete=True,
                                                extra=NUMBER_OF_INLINE_FORMS
                                                )


class AssetsubcategoryUpdateForm(forms.ModelForm):
    class Meta:
        model = Assetsubcategory
        fields = '__all__'

    def __init__(self, *args, **kwargs):
        self.request = kwargs.pop("request")
        category_ref = kwargs.pop("category_ref")
        super(AssetsubcategoryUpdateForm, self).__init__(*args, **kwargs)
        self.helper = FormHelper(self)

        instance = getattr(self, 'instance', None)
        if instance and instance.pk:
            self.fields['subcategoryid'].widget.attrs['readonly'] = True

        self.fields['assetcategory'].widget.attrs['autocomplete'] = 'off'
        self.fields['subcategoryid'].widget.attrs['autocomplete'] = 'off'
        self.fields['subcategorydesc'].widget.attrs['autocomplete'] = 'off'

        self.fields['assetcategory'].widget.attrs['class'] = 'select2'
        self.fields['assetcategory'].widget.attrs['id'] = 'id_assetcategory'
        self.fields['assetcategory'].widget = Select(choices=[(q.categoryid, q.category) for q in
                                                     Assetcategory.objects.filter(autoref=category_ref)])
        self.helper.use_custom_control = True
        self.helper.form_id = 'assetsubcategory-update-form'
        self.helper.form_class = 'assetsubcategory-update-form'
        self.helper.form_method = 'POST'
        self.helper.form_action = reverse('global_setup:fixed_assets:assetsubcategory_update',
                                          kwargs={'pk': self.instance.autoref})
        self.helper.layout = Layout(
            Fieldset(
                '',
                Row(
                    Div(Column('assetcategory', css_class="form-group mb-0"), css_class='col-md-12'),
                    Div(Column('subcategoryid', css_class="form-group mb-0"), css_class='col-md-2'),
                    Div(Column('subcategorydesc', css_class="form-group mb-0"), css_class='col-md-10'),
                )
            ),

            ButtonHolder(
                Button('btn-assetsubcategory-update', 'Update', css_class='btn-blue',
                       css_id='btn-assetsubcategory-update'),
                Button('close', 'Cancel', css_class='btn-danger btn-update-close',
                       css_id='btn-assetsubcategory-update-close'),
                css_class='modal-footer',
            ),
        )
