from functools import wraps

from django.contrib.auth.decorators import login_required, user_passes_test
from django.shortcuts import redirect

from .views import bursar_check


def _redirect_view(route_name, access_check=None):
    def decorate(view):
        if access_check is not None:
            view = user_passes_test(access_check)(view)
        return login_required(view, login_url='show_login')

    @decorate
    @wraps(_redirect_view)
    def view(request, *args, **kwargs):
        return redirect(route_name)

    return view


bursar_food = _redirect_view('bursar_dashboard', bursar_check)
bursar_food_student = _redirect_view('bursar_dashboard', bursar_check)
bursar_grants = _redirect_view('bursar_dashboard', bursar_check)
edit_expense = _redirect_view('expense_management', bursar_check)
bursar_invoice = _redirect_view('fee_records', bursar_check)
payment_receipt = _redirect_view('payment_reports', bursar_check)
food_receipt = _redirect_view('bursar_dashboard', bursar_check)
bursar_payroll = _redirect_view('payment_reports', bursar_check)
bursar_payslip = _redirect_view('payment_reports', bursar_check)
my_payslips = _redirect_view('teacher_dashboard')
my_payslip_detail = _redirect_view('teacher_dashboard')
student_invoice = _redirect_view('student_fee_statement')
manage_school_profile = _redirect_view('settings')
delete_uniform_item = _redirect_view('settings')
