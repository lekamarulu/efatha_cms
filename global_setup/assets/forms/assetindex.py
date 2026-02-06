from crispy_forms.helper import FormHelper
from crispy_forms.layout import Layout, Fieldset, Row, Div, Column, \
    ButtonHolder, Button
from django import forms
from django.forms import Select
from django.urls import reverse

from fixed_assets.custom_layout_object import *
from main.models import Assetcategory, Assetsubcategory, Assetindex


# Asset Index
class AssetindexCreateForm(forms.ModelForm):
    class Meta:
        model = Assetindex
        # fields = '__all__'
        exclude = ['itemno']
        widgets = {
            'subcategoryid': forms.Select(choices=[('', '---------')],
                                          attrs={'class': 'select2', 'id': 'id_subcategory'})
        }

    def __init__(self, *args, **kwargs):
        category = kwargs.pop('category', None)
        subcategory = kwargs.pop('subcategory', None)
        self.request = kwargs.pop("request")
        super(AssetindexCreateForm, self).__init__(*args, **kwargs)
        self.helper = FormHelper(self)

        self.fields['assetcategory'].widget = Select(choices=[(q.categoryid, q.category) for q in
                                                              Assetcategory.objects.filter(categoryid=category)])

        self.fields['subcategoryid'].widget = Select(choices=[(q.subcategoryid, q.subcategorydesc) for q in
                                                              Assetsubcategory.objects.filter(
                                                                  subcategoryid=subcategory)])

        self.fields['assetcategory'].widget.attrs['class'] = 'select2'
        self.fields['assetcategory'].widget.attrs['id'] = 'id_category'

        # self.fields['itemno'].widget.attrs['autocomplete'] = 'off'
        self.fields['itemdesc'].widget.attrs['autocomplete'] = 'off'
        self.fields['assetcategory'].widget.attrs['autocomplete'] = 'off'
        self.fields['subcategoryid'].widget.attrs['autocomplete'] = 'off'
        self.fields['status'].widget.attrs['autocomplete'] = 'off'

        self.helper.use_custom_control = True
        self.helper.form_id = 'assetindex-create-form'
        self.helper.form_class = 'assetindex-create-form'
        self.helper.form_method = 'POST'
        self.helper.form_enctype = 'multipart/form-data'
        self.helper.form_action = reverse('global_setup:fixed_assets:assetindex_create')
        self.helper.layout = Layout(
            Fieldset(
                '',
                Row(
                    Div(Column('assetcategory', css_class="form-group mb-0"), css_class='col-md-6'),
                    Div(Column('subcategoryid', css_class="form-group mb-0"), css_class='col-md-6'),
                    # Div(Column('itemno', css_class="form-group mb-0"), css_class='col-md-6'),
                    Div(Column('itemdesc', css_class="form-group mb-0"), css_class='col-md-6'),
                    Div(Column('hasserialno', css_class="form-group mb-0"), css_class='col-md-6'),
                    Div(Column('status', css_class="form-group mb-0"), css_class='col-md-6'),
                    Div(Column('photolink', css_class="form-group mb-0"), css_class='col-md-6'),
                )
            ),

            ButtonHolder(
                Button('btn-assetindex-save', 'Save', css_class='btn-blue',
                       css_id='btn-assetindex-save'),
                Button('btn-assetindex-create-close', 'Cancel',
                       css_class='btn-danger btn-create-close',
                       css_id='btn-assetindex-create-close'),
                css_class='modal-footer',
            ),
        )

        if 'assetcategory' in self.data:
            try:
                categoryid = self.data.get('assetcategory')
                self.fields['subcategoryid'].choices = [(z.subcategoryid, z.subcategorydesc) for z in
                                                        Assetsubcategory.objects.filter(
                                                            assetcategory=categoryid).order_by('subcategoryid')],


            except (ValueError, TypeError):
                pass  # invalid input from the client; ignore and fallback to empty subcategory queryset


class AssetindexUpdateForm(forms.ModelForm):
    class Meta:
        model = Assetindex
        fields = '__all__'

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        instance = getattr(self, 'instance', None)

        self.fields['assetcategory'].disabled = True
        self.fields['subcategoryid'].disabled = True
        self.fields['itemno'].disabled = True

        self.fields['subcategoryid'].widget.attrs['id'] = 'id_subcategory'
        self.fields['subcategoryid'].widget = Select(choices=[(z.subcategoryid, z.subcategorydesc) for z in
                                                              Assetsubcategory.objects.filter(
                                                                  assetcategory__categoryid=self.instance.assetcategory.categoryid)])

        self.fields['itemdesc'].widget.attrs['autocomplete'] = 'off'
        self.fields['assetcategory'].widget.attrs['autocomplete'] = 'off'
        self.fields['subcategoryid'].widget.attrs['autocomplete'] = 'off'
        self.fields['status'].widget.attrs['autocomplete'] = 'off'

        self.fields['assetcategory'].widget.attrs['class'] = 'select2'
        self.fields['assetcategory'].widget.attrs['id'] = 'id_category'

        self.helper = FormHelper()
        self.helper.use_custom_control = True
        self.helper.form_enctype = 'multipart/form-data'

        self.helper.form_id = 'assetindex-update-form'
        self.helper.form_class = 'assetindex-update-form'
        self.helper.form_method = 'POST'
        self.helper.form_action = reverse('global_setup:fixed_assets:assetindex_update',
                                          kwargs={'pk': self.instance.autoref})
        self.helper.layout = Layout(
            Fieldset(
                '',
                Row(
                    Div(Column('assetcategory', css_class="form-group mb-0"), css_class='col-md-6'),
                    Div(Column('subcategoryid', css_class="form-group mb-0"), css_class='col-md-6'),
                    Div(Column('itemno', css_class="form-group mb-0"), css_class='col-md-6'),
                    Div(Column('itemdesc', css_class="form-group mb-0"), css_class='col-md-6'),
                    Div(Column('hasserialno', css_class="form-group mb-0"), css_class='col-md-6'),
                    Div(Column('status', css_class="form-group mb-0"), css_class='col-md-6'),
                    Div(Column('photolink', css_class="form-group mb-0"), css_class='col-md-6'),
                )
            ),

            ButtonHolder(
                Button('btn-assetindex-update', 'Update', css_class='btn-blue',
                       css_id='btn-assetindex-update'),
                Button('close', 'Cancel', css_class='btn-danger btn-update-close',
                       css_id='btn-assetindex-update-close'),
                css_class='modal-footer',
            ),
        )

        if 'assetcategory' in self.data:
            try:
                categoryid = self.data.get('assetcategory')
                self.fields['subcategoryid'].choices = [(z.subcategoryid, z.subcategorydesc) for z in
                                                        Assetsubcategory.objects.filter(
                                                            assetcategory=categoryid).order_by('subcategoryid')],
            except (ValueError, TypeError):
                pass  # invalid input from the client; ignore and fallback to empty subcategory queryset
