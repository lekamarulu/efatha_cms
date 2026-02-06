from crispy_forms.helper import FormHelper
from crispy_forms.layout import Layout, Fieldset, Row, Div, Column, \
    ButtonHolder, Button
from django import forms
from django.forms import HiddenInput
from django.forms.models import modelformset_factory
from django.urls import reverse

from global_setup.models import Leadershiprole


class LeadershiproleCreateForm(forms.ModelForm):
    class Meta:
        model = Leadershiprole
        fields = '__all__'

    def __init__(self, *args, **kwargs):
        # self.request = kwargs.pop("request")
        super(LeadershiproleCreateForm, self).__init__(*args, **kwargs)
        self.helper = FormHelper(self)

        self.fields['name_lang1'].widget.attrs['autocomplete'] = 'off'
        self.fields['name_lang2'].widget.attrs['autocomplete'] = 'off'

        self.helper.use_custom_control = True
        self.helper.form_id = 'leadershiprole-create-form'
        self.helper.form_class = 'leadershiprole-create-form'
        self.helper.form_method = 'POST'
        self.helper.form_action = reverse('global_setup:lookup:leadershiprole_create')
        self.helper.layout = Layout(
            Fieldset(
                '',
                Row(
                    Div(Column('name_lang1', css_class="form-group mb-0"), css_class='col-md-8')
                ),
                Row(
                    Div(Column('name_lang2', css_class="form-group mb-0"), css_class='col-md-8'),
                )
            ),

            ButtonHolder(
                Button('btn-leadershiprole-save', 'Save', css_class='btn-blue',
                       css_id='btn-leadershiprole-save'),
                Button('btn-leadershiprole-create-close', 'Cancel',
                       css_class='btn-danger btn-create-close',
                       css_id='btn-leadershiprole-create-close'),
                css_class='modal-footer',
            ),
        )


class LeadershiproleUpdateForm(forms.ModelForm):
    class Meta:
        model = Leadershiprole
        fields = '__all__'

    def __init__(self, *args, **kwargs):
        self.request = kwargs.pop("request")
        super(LeadershiproleUpdateForm, self).__init__(*args, **kwargs)
        self.helper = FormHelper(self)

        instance = getattr(self, 'instance', None)

        self.fields['name_lang1'].widget.attrs['autocomplete'] = 'off'
        self.fields['name_lang2'].widget.attrs['autocomplete'] = 'off'

        self.helper.use_custom_control = True
        self.helper.form_id = 'leadershiprole-update-form'
        self.helper.form_class = 'leadershiprole-update-form'
        self.helper.form_method = 'POST'
        self.helper.form_action = reverse('global_setup:lookup:leadershiprole_update',
                                          kwargs={'pk': self.instance.pk})
        self.helper.layout = Layout(
            Fieldset(
                '',
                Row(
                    Div(Column('name_lang1', css_class="form-group mb-0"), css_class='col-md-8')
                ),
                Row(
                    Div(Column('name_lang2', css_class="form-group mb-0"), css_class='col-md-8'),
                )
            ),

            ButtonHolder(
                Button('btn-leadershiprole-update', 'Update', css_class='btn-blue',
                       css_id='btn-leadershiprole-update'),
                Button('close', 'Cancel', css_class='btn-danger btn-update-close',
                       css_id='btn-leadershiprole-update-close'),
                css_class='modal-footer',
            ),
        )


class LeadershiproleForm(forms.ModelForm):
    class Meta:
        model = Leadershiprole
        fields = ('name_lang1', 'name_lang2')

    def __init__(self, *args, **kwargs):
        super(LeadershiproleForm, self).__init__(*args, **kwargs)

        self.helper = FormHelper()
        self.fields['name_lang1'].widget.attrs['autocomplete'] = 'off'
        self.fields['name_lang2'].widget.attrs['autocomplete'] = 'off'
        self.helper.form_show_labels = False
        self.helper.layout = Layout(
            Fieldset(
                '',
                Row(
                    Div(Column('name_lang1', css_class="form-group mb-0"), css_class='col-md-8')
                ),
                Row(
                    Div(Column('name_lang2', css_class="form-group mb-0"), css_class='col-md-8'),
                )
            ),
        )


LeadershiproleFormSet = modelformset_factory(Leadershiprole,
                                     form=LeadershiproleForm,
                                     extra=1)
