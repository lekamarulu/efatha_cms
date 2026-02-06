# from crispy_forms.helper import FormHelper
# from crispy_forms.layout import Layout, Fieldset, Row, Div, Column, \
#     ButtonHolder, Button
# from django import forms
# from django.forms import HiddenInput
# from django.forms.models import modelformset_factory
# from django.urls import reverse
#
# from global_setup.models import Branch
#
#
# class BranchCreateForm(forms.ModelForm):
#     class Meta:
#         model = Branch
#         fields = '__all__'
#
#     def __init__(self, *args, **kwargs):
#         # self.request = kwargs.pop("request")
#         super(BranchCreateForm, self).__init__(*args, **kwargs)
#         self.helper = FormHelper(self)
#
#         self.fields['branch_ref'].widget.attrs['autocomplete'] = 'off'
#         self.fields['name_lang1'].widget.attrs['autocomplete'] = 'off'
#         self.fields['name_lang2'].widget.attrs['autocomplete'] = 'off'
#
#         self.helper.use_custom_control = True
#         self.helper.form_id = 'branch-create-form'
#         self.helper.form_class = 'branch-create-form'
#         self.helper.form_method = 'POST'
#         self.helper.form_action = reverse('global_setup:lookup:branch_create')
#         self.helper.layout = Layout(
#             Fieldset(
#                 '',
#                 Row(
#                     Div(Column('branch_ref', css_class="form-group mb-0"), css_class='col-md-4'),
#                 ),
#                 Row(
#                     Div(Column('name_lang1', css_class="form-group mb-0"), css_class='col-md-8')
#                 ),
#                 Row(
#                     Div(Column('name_lang2', css_class="form-group mb-0"), css_class='col-md-0'),
#                 )
#             ),
#
#             ButtonHolder(
#                 Button('btn-branch-save', 'Save', css_class='btn-blue',
#                        css_id='btn-branch-save'),
#                 Button('btn-branch-create-close', 'Cancel',
#                        css_class='btn-danger btn-create-close',
#                        css_id='btn-branch-create-close'),
#                 css_class='modal-footer',
#             ),
#         )
#
#
# class BranchUpdateForm(forms.ModelForm):
#     class Meta:
#         model = Branch
#         fields = '__all__'
#
#     def __init__(self, *args, **kwargs):
#         self.request = kwargs.pop("request")
#         super(BranchUpdateForm, self).__init__(*args, **kwargs)
#         self.helper = FormHelper(self)
#
#         instance = getattr(self, 'instance', None)
#
#         self.fields['branch_ref'].widget.attrs['autocomplete'] = 'off'
#         self.fields['name_lang1'].widget.attrs['autocomplete'] = 'off'
#         self.fields['name_lang2'].widget.attrs['autocomplete'] = 'off'
#
#         self.helper.use_custom_control = True
#         self.helper.form_id = 'branch-update-form'
#         self.helper.form_class = 'branch-update-form'
#         self.helper.form_method = 'POST'
#         self.helper.form_action = reverse('global_setup:lookup:branch_update',
#                                           kwargs={'pk': self.instance.pk})
#         self.helper.layout = Layout(
#             Fieldset(
#                 '',
#                 Row(
#                     Div(Column('branch_ref', css_class="form-group mb-0"), css_class='col-md-12')
#                 ),Row(
#                     Div(Column('name_lang1', css_class="form-group mb-0"), css_class='col-md-12')
#                 ),
#                 Row(
#                     Div(Column('name_lang2', css_class="form-group mb-0"), css_class='col-md-6'),
#                 )
#             ),
#
#             ButtonHolder(
#                 Button('btn-branch-update', 'Update', css_class='btn-blue',
#                        css_id='btn-branch-update'),
#                 Button('close', 'Cancel', css_class='btn-danger btn-update-close',
#                        css_id='btn-branch-update-close'),
#                 css_class='modal-footer',
#             ),
#         )
#
#
# class BranchForm(forms.ModelForm):
#     class Meta:
#         model = Branch
#         fields = ('branch_ref','name_lang1', 'name_lang2')
#
#     def __init__(self, *args, **kwargs):
#         super(BranchForm, self).__init__(*args, **kwargs)
#
#         self.helper = FormHelper()
#         self.fields['branch_ref'].widget.attrs['autocomplete'] = 'off'
#         self.fields['name_lang1'].widget.attrs['autocomplete'] = 'off'
#         self.fields['name_lang2'].widget.attrs['autocomplete'] = 'off'
#         self.helper.form_show_labels = False
#         self.helper.layout = Layout(
#             Fieldset(
#                 '',
#                 Row(
#                     Div(Column('branch_ref', css_class="form-group mb-0"), css_class='col-md-8')
#                 ),Row(
#                     Div(Column('name_lang1', css_class="form-group mb-0"), css_class='col-md-8')
#                 ),
#                 Row(
#                     Div(Column('name_lang2', css_class="form-group mb-0"), css_class='col-md-6'),
#                 )
#             ),
#         )
#
#
# BranchFormSet = modelformset_factory(Branch,
#                                      form=BranchForm,
#                                      extra=1)


from django import forms
from django.urls import reverse
from crispy_forms.helper import FormHelper
from crispy_forms.layout import Layout, Fieldset, Row, Column, Div, ButtonHolder, Button

from global_setup.models import Branch,Region


class BranchCreateForm(forms.ModelForm):
    photo_file = forms.ImageField(required=False)

    class Meta:
        model = Branch
        fields = [
            'branch_ref',
            'name_lang1',
            'region',
            'region_ref',
            'latitude',
            'longitude',
            # 'photo',
            # 'photo_file',
            # 'photo_date_updated',
            'is_collection',
        ]

    def __init__(self, *args, **kwargs):
        super(BranchCreateForm, self).__init__(*args, **kwargs)

        self.helper = FormHelper(self)

        # Field attributes
        self.fields['branch_ref'].widget.attrs['autocomplete'] = 'off'
        self.fields['name_lang1'].widget.attrs['autocomplete'] = 'off'

        self.helper.use_custom_control = True
        self.helper.form_id = 'branch-create-form'
        self.helper.form_class = 'branch-create-form'
        self.helper.form_method = 'POST'
        self.helper.form_action = reverse('global_setup:lookup:branch_create')

        self.helper.layout = Layout(
            Fieldset(
                '',
                Row(
                    Div(Column('branch_ref'), css_class='col-md-4'),
                    Div(Column('region'), css_class='col-md-4'),
                    Div(Column('region_ref'), css_class='col-md-4'),
                ),
                Row(
                    Div(Column('name_lang1'), css_class='col-md-6'),
                    Div(Column('is_collection'), css_class='col-md-6'),
                ),
                Row(
                    Div(Column('latitude'), css_class='col-md-4'),
                    Div(Column('longitude'), css_class='col-md-4'),
                    # Div(Column('photo_date_updated'), css_class='col-md-4'),
                ),
                # Row(
                #     Div(Column('photo_file'), css_class='col-md-12'),
                # ),
            ),

            ButtonHolder(
                Button(
                    'btn-branch-save',
                    'Save',
                    css_class='btn-blue',
                    css_id='btn-branch-save'
                ),
                Button(
                    'btn-branch-create-close',
                    'Cancel',
                    css_class='btn-danger btn-create-close',
                    css_id='btn-branch-create-close'
                ),
                css_class='modal-footer',
            ),
        )
        
        
class BranchUpdateForm(forms.ModelForm):
    class Meta:
        model = Branch
        fields = [
            'branch_ref',
            'name_lang1',
            'region',
            'region_ref',
            'latitude',
            'longitude',
            # 'photo',
            # 'photo_date_updated',
            'is_collection',
        ]

    def __init__(self, *args, **kwargs):
        self.request = kwargs.pop("request", None)
        super(BranchUpdateForm, self).__init__(*args, **kwargs)

        self.helper = FormHelper(self)

        self.fields['branch_ref'].widget.attrs['autocomplete'] = 'off'
        self.fields['name_lang1'].widget.attrs['autocomplete'] = 'off'

        self.helper.use_custom_control = True
        self.helper.form_id = 'branch-update-form'
        self.helper.form_class = 'branch-update-form'
        self.helper.form_method = 'POST'
        self.helper.form_action = reverse(
            'global_setup:lookup:branch_update',
            kwargs={'pk': self.instance.pk}
        )

        self.helper.layout = Layout(
            Fieldset(
                '',
                Row(
                    Div(Column('branch_ref'), css_class='col-md-4'),
                    Div(Column('region'), css_class='col-md-4'),
                    Div(Column('region_ref'), css_class='col-md-4'),
                ),
                Row(
                    Div(Column('name_lang1'), css_class='col-md-6'),
                    Div(Column('is_collection'), css_class='col-md-6'),
                ),
                Row(
                    Div(Column('latitude'), css_class='col-md-4'),
                    Div(Column('longitude'), css_class='col-md-4'),
                    # Div(Column('photo_date_updated'), css_class='col-md-4'),
                ),
                # Row(
                #     Div(Column('photo'), css_class='col-md-12'),
                # ),
            ),

            ButtonHolder(
                Button(
                    'btn-branch-update',
                    'Update',
                    css_class='btn-blue',
                    css_id='btn-branch-update'
                ),
                Button(
                    'btn-branch-update-close',
                    'Cancel',
                    css_class='btn-danger btn-update-close',
                    css_id='btn-branch-update-close'
                ),
                css_class='modal-footer',
            ),
        )
