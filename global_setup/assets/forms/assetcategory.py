from crispy_forms.helper import FormHelper
from crispy_forms.layout import Layout, Fieldset, Row, Div, Column, \
    ButtonHolder, Button
from django import forms
from django.urls import reverse

from main.models import Transref, Assetcategory, Deprmethod


class AssetcategoryCreateForm(forms.ModelForm):
    class Meta:
        model = Assetcategory
        # fields = '__all__'
        exclude = ['deprrate']

        blankline = [(None, '---------')]

        qs1 = Transref.objects.filter(accclassid__accounttype='ASSET').order_by('transcode')
        qs2 = Transref.objects.filter(accclassid__accounttype='EXPENDITURE').order_by('transcode')

        widgets = {
            'deprcode': forms.Select(choices=blankline + [(t.transcode, t.transcode + ' - ' + t.codedesc) for t in qs2],
                                     attrs={'class': 'select2', 'id': 'id_deprcode'}),

            'accumimpaircode': forms.Select(
                choices=blankline + [(t.transcode, t.transcode + ' - ' + t.codedesc) for t in qs1],
                attrs={'class': 'select2', 'id': 'id_accumimpaircode'}),

            'impairmentcode': forms.Select(
                choices=blankline + [(t.transcode, t.transcode + ' - ' + t.codedesc) for t in qs2],
                attrs={'class': 'select2', 'id': 'id_impairmentcode'})
        }

    def __init__(self, *args, **kwargs):
        self.request = kwargs.pop("request")
        super(AssetcategoryCreateForm, self).__init__(*args, **kwargs)
        self.helper = FormHelper(self)
        # self.fields['deprrate'].widget.attrs['autocomplete'] = 'off'
        # self.fields['deprrate'].disabled = True

        self.fields['categoryid'].widget.attrs['autocomplete'] = 'off'
        self.fields['category'].widget.attrs['autocomplete'] = 'off'
        self.fields['deprmethod'].widget.attrs['autocomplete'] = 'off'
        # self.fields['deprrate'].widget.attrs['autocomplete'] = 'off'
        self.fields['lifeuom'].widget.attrs['autocomplete'] = 'off'
        self.fields['transref'].widget.attrs['autocomplete'] = 'off'
        self.fields['deprcode'].widget.attrs['autocomplete'] = 'off'
        self.fields['accumimpaircode'].widget.attrs['autocomplete'] = 'off'
        self.fields['impairmentcode'].widget.attrs['autocomplete'] = 'off'

        self.fields['deprmethod'].widget.attrs['class'] = 'select2'
        self.fields['lifeuom'].widget.attrs['class'] = 'select2'
        self.fields['transref'].widget.attrs['class'] = 'select2'
        self.fields['deprcode'].widget.attrs['class'] = 'select2'
        self.fields['accumimpaircode'].widget.attrs['class'] = 'select2'
        self.fields['impairmentcode'].widget.attrs['class'] = 'select2'

        self.fields['transref'].queryset = Transref.objects.filter(accclassid__accounttype='ASSET')
        self.fields['deprmethod'].queryset = Deprmethod.objects.filter(deprmethodid='SL')

        self.helper.use_custom_control = True
        self.helper.form_id = 'assetcategory-create-form'
        self.helper.form_class = 'assetcategory-create-form'
        self.helper.form_method = 'POST'
        self.helper.form_action = reverse('global_setup:fixed_assets:assetcategory_create')
        self.helper.layout = Layout(
            Fieldset(
                '',
                Row(
                    Div(Column('categoryid', css_class="form-group mb-0"), css_class='col-md-3'),
                    Div(Column('category', css_class="form-group mb-0"), css_class='col-md-9'),
                    Div(Column('lifeyears', css_class="form-group mb-0"), css_class='col-md-3'),
                    Div(Column('lifeuom', css_class="form-group mb-0"), css_class='col-md-3'),
                    Div(Column('deprmethod', css_class="form-group mb-0"), css_class='col-md-6')
                ),
                Row(
                    # Div(Column('deprrate', css_class="form-group mb-0"), css_class='col-md-3'),
                    Div(Column('transref', css_class="form-group mb-0"), css_class='col-md-6'),
                    Div(Column('deprcode', css_class="form-group mb-0"), css_class='col-md-6'),
                    Div(Column('accumimpaircode', css_class="form-group mb-0"), css_class='col-md-6'),
                    Div(Column('impairmentcode', css_class="form-group mb-0"), css_class='col-md-6'),
                )
            ),

            ButtonHolder(
                Button('btn-assetcategory-save', 'Save', css_class='btn-blue',
                       css_id='btn-assetcategory-save'),
                Button('btn-assetcategory-create-close', 'Cancel', css_class='btn-danger btn-create-close',
                       css_id='btn-assetcategory-create-close'),
                css_class='modal-footer',
            ),
        )


class AssetcategoryUpdateForm(forms.ModelForm):
    class Meta:
        model = Assetcategory
        fields = '__all__'
        blankline = [('', '---------')]

        qs1 = Transref.objects.filter(accclassid__accounttype='ASSET').order_by('transcode')
        qs2 = Transref.objects.filter(accclassid__accounttype='EXPENDITURE').order_by('transcode')

        widgets = {
            'deprcode': forms.Select(choices=blankline + [(t.transcode, t.transcode + ' - ' + t.codedesc) for t in qs2],
                                     attrs={'class': 'select2', 'id': 'id_deprcode'}),

            'accumimpaircode': forms.Select(
                choices=blankline + [(t.transcode, t.transcode + ' - ' + t.codedesc) for t in qs1],
                attrs={'class': 'select2', 'id': 'id_accumimpaircode'}),

            'impairmentcode': forms.Select(
                choices=blankline + [(t.transcode, t.transcode + ' - ' + t.codedesc) for t in qs2],
                attrs={'class': 'select2', 'id': 'id_impairmentcode'})
        }

    def __init__(self, *args, **kwargs):
        self.request = kwargs.pop("request")
        super(AssetcategoryUpdateForm, self).__init__(*args, **kwargs)
        self.helper = FormHelper(self)

        instance = getattr(self, 'instance', None)
        if instance and instance.pk:
            self.fields['categoryid'].widget.attrs['readonly'] = True

        self.fields['category'].widget.attrs['autocomplete'] = 'off'
        self.fields['lifeyears'].widget.attrs['autocomplete'] = 'off'
        self.fields['lifeuom'].widget.attrs['autocomplete'] = 'off'
        self.fields['deprmethod'].widget.attrs['autocomplete'] = 'off'
        self.fields['deprrate'].widget.attrs['autocomplete'] = 'off'
        self.fields['transref'].widget.attrs['autocomplete'] = 'off'
        self.fields['deprcode'].widget.attrs['autocomplete'] = 'off'
        self.fields['accumimpaircode'].widget.attrs['autocomplete'] = 'off'
        self.fields['impairmentcode'].widget.attrs['autocomplete'] = 'off'
        self.fields['deprmethod'].queryset = Deprmethod.objects.filter(deprmethodid='SL')

        # self.fields['lifeyears'].widget.attrs['class'] = 'id_lifeyears'
        # self.fields['deprrate'].widget.attrs['class'] = 'id_deprrate'

        self.helper.use_custom_control = True
        self.helper.form_id = 'assetcategory-update-form'
        self.helper.form_class = 'assetcategory-update-form'
        self.helper.form_method = 'POST'
        self.helper.form_action = reverse('global_setup:fixed_assets:assetcategory_update',
                                          kwargs={'pk': self.instance.autoref})
        self.helper.layout = Layout(
            Fieldset(
                '',
                Row(
                    Div(Column('categoryid', css_class="form-group mb-0"), css_class='col-md-3'),
                    Div(Column('category', css_class="form-group mb-0"), css_class='col-md-9'),
                    Div(Column('lifeyears', css_class="form-group mb-0"), css_class='col-md-3'),
                    Div(Column('lifeuom', css_class="form-group mb-0"), css_class='col-md-3'),
                    Div(Column('deprmethod', css_class="form-group mb-0"), css_class='col-md-3'),
                    Div(Column('deprrate', css_class="form-group mb-0"), css_class='col-md-3'),
                    Div(Column('transref', css_class="form-group mb-0"), css_class='col-md-6'),
                    Div(Column('deprcode', css_class="form-group mb-0"), css_class='col-md-6'),
                    Div(Column('accumimpaircode', css_class="form-group mb-0"), css_class='col-md-6'),
                    Div(Column('impairmentcode', css_class="form-group mb-0"), css_class='col-md-6'),
                )
            ),

            ButtonHolder(
                Button('btn-assetcategory-update', 'Update', css_class='btn-blue',
                       css_id='btn-assetcategory-update'),
                Button('close', 'Cancel', css_class='btn-danger btn-update-close',
                       css_id='btn-assetcategory-update-close'),
                css_class='modal-footer',
            ),
        )
