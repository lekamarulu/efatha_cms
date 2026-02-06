import datetime

from django.contrib.auth.models import User
from django.contrib.contenttypes.models import ContentType
from django.core.exceptions import ValidationError

now = datetime.datetime.now()

def validate_positive(value):
    if value < 0:
        raise ValidationError(('Positive value expected!'),
                              params={'value': value},
                              )

