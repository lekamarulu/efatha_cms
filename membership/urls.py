from django.urls import path, include

from .views import SendBill, PayBill, SendBillResponse, SendBillSmsView, \
    CancelBill, SendSmsAlertView

urlpatterns = [
    path('api/v1/', include([
        path('send-bill', SendBill.as_view(), name='send-bill'),
        path('send-bill-bulk', SendBill.as_view(), name='send-bill-bulk'),
        path('send-bill-response', SendBillResponse.as_view(), name='send-bill-response'),
        path('send-bill-sms', SendBillSmsView.as_view(), name='send-bill-sms'),
        path('pay-bill', PayBill.as_view(), name='pay-bill'),
        path('cancel-bill', CancelBill.as_view(), name='cancel-bill'),
        path('send-alert-sms', SendSmsAlertView.as_view(), name='send-alert-sms'),
    ]))
]


