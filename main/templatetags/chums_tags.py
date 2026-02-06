from datetime import datetime
from django import template
from django.contrib.auth import get_user_model

register = template.Library()


# @register.filter(name='has_group')
# def has_group(user, group_name):
#     return user.groups.filter(name=group_name).exists()
#
#
# @register.filter(name='transcode_total_amount')
# def transcode_total_amount(activity_list):
#     sum = 0
#     for transcode in activity_list:
#         sum += transcode.amount
#
#     return sum
#
#
# @register.filter(name='voucher_total_amount')
# def voucher_total_amount(voucher):
#     sum = 0
#     for v in voucher:
#         sum += v.amount
#
#     return sum
#
#
# @register.filter(name='reassigned_employee')
# def reassigned_employee(reassignedemployeeid):
#     reassigned = Employee.objects.filter(payeeid=reassignedemployeeid).first()
#
#     return reassigned
#
#
# @register.filter(name='activity_desc')
# def activity_desc(activityid):
#     activity = Activity.objects.filter(activityid=activityid).first()
#
#     return activity
#
#
# @register.filter(name='transcode_desc')
# def transcode_desc(transcode):
#     transcode = Transref.objects.filter(transcode=transcode).first()
#
#     return transcode.codedesc
#
#
# @register.filter(name='transcode')
# def transcode(transcode):
#     transcode = Transref.objects.filter(transcode=transcode).first()
#
#     return transcode
#
#
# @register.filter(name='total_imprest_amount')
# def total_imprest_amount(codes):
#     sum = 0
#     for d in codes:
#         sum += d.amount
#
#     return sum
#
#
# @register.filter(name='invoice_activity_code')
# def invoice_activity_code(code):
#     codes = Projectactivitycode.objects.filter(project=code.project, activityid=code.activityid)
#
#     return codes
#
#
# @register.filter(name='clean_link')
# def clean_link(link):
#     specialChars = "'()"
#     for specialChar in specialChars:
#         link = link.replace(specialChar, '')
#         # print(link) # A,Quick,brown,fox,jumped,over,the,lazy,dog
#         link = link.replace(',', ' ')
#         # print(link)
#
#     return link
#
#
@register.filter(name='user')
def user(id):
    User = get_user_model()

    user = User.objects.filter(username=id).first()
    if user:
        return user.first_name + ' ' + user.last_name
    else:
        if id:
            return id
        else:
            return ''


# @register.filter(name='employeename')
# def employeename(id):
#     user = Employee.objects.filter(userid=id).first()
#
#     if user:
#         if user.middlename:
#             name = user.firstname + ' ' + user.middlename + ' ' + user.surname
#         else:
#             name = user.firstname + ' ' + user.surname
#         return name
#     else:
#         return id
#
#
# @register.filter(name='employee')
# def employee(id):
#     employee = Employee.objects.filter(payeeid=id).first()
#
#     return employee
#
#
# @register.filter(name='region')
# def region(id):
#     region = Companyregion.objects.filter(regionid=id).first()
#
#     return region
#
#
# @register.filter(name='ranges')
# def ranges(number):
#     return range(number)
#
#
@register.filter(name='convert24')
def convert24(time):
    time = time.strftime('%H:%M')
    # Parse the time string into a datetime object
    # t = datetime.strptime(time, '%I:%M')
    # Format the datetime object into a 24-hour time string
    return time
    # return t.strftime('%H:%M')


# @register.simple_tag
# def time_in_range(start, end, reservation):
#     reservation_start = convert24(reservation.starttime)
#     reservation_end = convert24(reservation.endtime)
#
#     start = float(str.replace(start, ':', '.'))
#     end = float(str.replace(end, ':', '.'))
#     reservation_start = float(str.replace(reservation_start, ':', '.'))
#     reservation_end = float(str.replace(reservation_end, ':', '.'))
#     # print(start)
#     # print(reservation_start)
#     # print(end)
#     # print(start <= reservation_start <= end)
#     if start >= reservation_start and end <= reservation_end:
#         return True
#     else:
#         return False
#     # return start <= reservation_start <= end
#
#
# @register.filter(name='weekday')
# def weekday(date):
#     return date.weekday() + 1
#     # return datetime.today().weekday() + 1
#
#
# @register.filter(is_safe=False)
# def subtract(value, arg):
#     """Subtract the arg to the value."""
#     try:
#         return int(value) - int(arg)
#     except (ValueError, TypeError):
#         try:
#             return value - arg
#         except Exception:
#             return ''
#
# #
# # @register.filter
# # def is_active_user(user):
# #     employee = Employee.objects.filter(userid=user)
# #     if employee:
# #         employee = employee.first()
# #         if employee.status == 'Active':
# #             return True
# #         else:
# #             return False
# #     else:
# #         return False
# #
# #     return exist
