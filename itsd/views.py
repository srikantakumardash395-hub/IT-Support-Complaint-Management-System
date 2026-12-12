from django.shortcuts import render,redirect , get_object_or_404, redirect 
from django.http import HttpResponse, JsonResponse
from django.contrib.auth import authenticate, login
from django.contrib.auth import update_session_auth_hash
from django.contrib.auth import logout
from django.contrib import messages
from .models import Department ,User,  It_team, Complainttype,  Complaintdesc, Usercomplaint
from django.utils import timezone
from django.contrib.auth.hashers import make_password, check_password
 






def admin_login(request) :
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)
        if user is not None and user.is_staff:  # admin check
            login(request, user)
            return redirect('department')  
        else:
            messages.error(request, "Invalid admin credentials.")
            return redirect('admin-login')
    
    return render(request, 'adminlogin.html')


#def department_details(request):
    #return render(request, 'department.html')

def department_details(request):
    context = ({
        'department' : Department.objects.all()
    })

    return render(request,'department.html', context)



def edit_department_view(request, dept_id):
    department = get_object_or_404(Department, pk=dept_id)

    if request.method == 'POST':
        department_name = request.POST.get('state')
        status = request.POST.get('status')

        #  update 
        department.department_name = department_name
        department.status = status
        department.save()

        return redirect('department') 

    return render(request, 'edit_department.html', {
        'obj': department,
        'department_status': department.status
    })



def delete_department(request, dept_id):
    department = get_object_or_404(Department, pk=dept_id)
    department.delete()
    return redirect('department')



#def add_user(request):
    #return render(request, 'add_user.html' )



# Show all users
def user_list(request):
    users = User.objects.select_related('department').all()
    return render(request, 'userdetails3.html', {'users': users})

# Add new user



def add_user(request):
    departments = Department.objects.all()

    if request.method == 'POST':
        department_name = request.POST.get('department')
        employee_name = request.POST.get('employee_name')
        ip_address = request.POST.get('ip_address')
        system_name = request.POST.get('system_name')
        mobile_no = request.POST.get('mobile_no')
        email_id = request.POST.get('email_id')

     
        if not all([department_name, employee_name, ip_address, system_name, mobile_no, email_id]):
            return render(request, 'add_user.html', {
                'departments': departments,
                'error': 'All required fields must be filled.'
            })

        
        try:
            department = Department.objects.get(department_name=department_name)
        except Department.DoesNotExist:
            return render(request, 'add_user.html', {
                'departments': departments,
                'error': 'Invalid department selected.'
            })

        # Save user data
        user = User(
            department=department,
            employee_name=employee_name,
            mobile_no=mobile_no,
            email_id=email_id,
            user_ip=ip_address, 
            sys_name=system_name,   
        )
        user.save()

        return redirect('user_details')  # Change to your desired success URL

    return render(request, 'add_user.html', {'departments': departments})






# Edit user view
def edit_user_view(request, id):
    user = get_object_or_404(User, pk=id)
    departments = Department.objects.filter(status='Active')

    if request.method == 'POST':
        user.employee_name = request.POST.get('employee_name')
        user.email_id = request.POST.get('email_id')
        user.mobile_no = request.POST.get('mobile_no')
        user.user_ip = request.POST.get('user_ip')
        user.sys_name = request.POST.get('sys_name')

        department_id = request.POST.get('department')
        try:
            user.department = Department.objects.get(pk=department_id)
        except Department.DoesNotExist:
            return render(request, 'edituser3.html', {
                'user': user,
                'departments': departments,
                'error': 'Selected department does not exist.',
                'title': 'Edit User'
            })

        user.save()
        return redirect('user-list')

    return render(request, 'edituser3.html', {
        'user': user,
        'departments': departments,
        'title': 'Edit User'
    })



def delete_user(request, id):
    user = get_object_or_404(User, id=id)
    user.delete()
    return redirect('user_details')  


def user_details_view(request):
    users = User.objects.select_related('department').all()
    return render(request, 'userdetails3.html', {'users': users})




#def edit_user_view(request):
    #return render(request, 'edituser3.html')




# List all IT Team Members
def it_team_list(request):
    it_members = It_team.objects.all()
    return render(request, 'itteam_list.html', {'it_members': it_members})

# Add new IT team member
def add_it_team(request):
    if request.method == 'POST':
        name = request.POST.get('employee_name')
        username = request.POST.get('username')
        mobile = request.POST.get('mobile')
        email = request.POST.get('email')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')

        if password != confirm_password:
            messages.error(request, 'Passwords do not match.')
            return redirect('add-it-team')

        It_team.objects.create(
            name=name,
            username=username,
            mobile_no=mobile,
            email_id=email,
            pssword=make_password(password),
            status='Active'
        )

        messages.success(request, 'IT Team member added successfully.')
        return redirect('it-team-list')

    return render(request, 'additteam3.html')

# Edit existing IT team member
def edit_it_team(request, id):
   team = get_object_or_404(It_team, pk=id)
   if request.method == 'POST':
        team.username = request.POST.get('username')
        #team.pssword = request.POST.get('pssword')
        #team.name = request.POST.get('name')
        team.name = request.POST.get('employee_name')  

        team.mobile_no = request.POST.get('mobile')
        team.email_id = request.POST.get('email')
        team.status = request.POST.get('status')
        team.save()
        return redirect('it-team-list')
   return render(request, 'edititteam2.html', {'team': team})

def delete_it_team(request, id):
    it_team = It_team.objects.get(pk=id)
    it_team.delete()
    messages.success(request, "IT Team member deleted successfully.")
    return redirect('it_team_details')




#def add_it_team(request):
       #return render(request, 'additteam3.html')

def it_team_details(request):
    it_teams = It_team.objects.all()  # or filter(status='Active') if you're using status
    return render(request, 'itteamdetails.html', {'it_teams': it_teams})







# Add complain view
#def add_complain(request):
    

    #return render(request, 'addcomp2.html')  

#def complain_type_details(request) :
    #return render(request, 'addcomptpdtls.html')


#def edit_complain_type(request) :
    #return render(request, 'editcomptyp5.html' )

#def add_complain_desc(request) :
    #return render(request, 'compdesctitle4.html')

def complaint_desc_details(request):
    if request.method == 'POST':
        complain_type_id = request.POST.get('complain_type')
        description = request.POST.get('description')
        Complaintdesc.objects.create(
            complain_type_id=complain_type_id,
            description=description
        )
    complaint_types = Complainttype.objects.filter(status='Active')
    complaint_descs = Complaintdesc.objects.all()
    return render(request, 'compdesctitle4.html', {
        'complaint_types': complaint_types,
        'complaint_descs': complaint_descs
    })

def edit_complaint_desc(request, cid):
    complaint_desc = get_object_or_404(Complaintdesc, com_desc_id=cid)
    complaint_types = Complainttype.objects.filter(status='Active')

    if request.method == 'POST':
        complaint_desc.complain_type_id = request.POST.get('complain_type')
        complaint_desc.description = request.POST.get('description')
        complaint_desc.status = 'Active'
        complaint_desc.save()
        return redirect('complaint-desc-details')

    return render(request, 'editcompdesc6.html', {
        'complaint_desc': complaint_desc,
        'complaint_types': complaint_types
    })



def delete_complaint_desc(request, cid):
    complaint_desc = get_object_or_404(Complaintdesc, com_desc_id=cid)
    complaint_desc.delete()
    return redirect('complaint-desc-details')




# Show all complaint types
def complain_type_details(request):
    if request.method == 'POST':
        complain_type = request.POST.get('complain_type')
        Complainttype.objects.create(complain_type=complain_type)

    complaint_types = Complainttype.objects.all()
    return render(request, 'addcomptpdtls.html', {'complaint_types': complaint_types})

# Add new complaint type
def add_complain_type(request):
    if request.method == 'POST':
        complain_type = request.POST.get('complain_type')
        status = request.POST.get('status')
        Complainttype.objects.create(complain_type=complain_type, status=status)
        return redirect('comp-type-details')
    return render(request, 'addcomptpdtls.html')

# Edit complaint type
def edit_complain_type(request, com_id):
    complain_type = Complainttype.objects.get(com_id=com_id)

    if request.method == 'POST':
        complain_type.complain_type = request.POST.get('complain_type')
        complain_type.status = request.POST.get('status')
        complain_type.save()
        return redirect('comp-type-details')  

    return render(request, 'editcomptyp5.html', {'complain_type': complain_type})


# Delete complaint type
def delete_complain_type(request, com_id):
    ctype = get_object_or_404(Complainttype, com_id=com_id)
    ctype.delete()
    return redirect('comp-type-details')






#def edit_complian_desc(request) :
    #return render(request, 'editcompdesc6.html')

#def user_complain_dtls(request) :
    #return render(request, 'usercompdetails.html')


def user_complaint_details(request):
    complaints = Usercomplaint.objects.all().select_related(
        'dpet_id', 'user_id', 'com_id', 'com_des_id', 'it_id'
    )
    return render(request, 'usercompdetails.html', {'complaints': complaints})



def add_complaint(request):
    departments = Department.objects.all()
    complaint_types = Complainttype.objects.all()
    it_team = It_team.objects.all()

    if request.method == 'POST':
        dept_id = request.POST['department']
        emp_id = request.POST['employee_name']
        email = request.POST['email']
        complain_type = request.POST['complain_type']
        complain_desc = request.POST['complain_description']
        forward_to = request.POST['forward_to']

        # Convert IDs to actual model instances
        dept = Department.objects.get(pk=dept_id)
        user = User.objects.get(pk=emp_id)
        com_type = Complainttype.objects.get(pk=complain_type)
        com_desc = Complaintdesc.objects.get(pk=complain_desc)
        forward_user = It_team.objects.get(pk=forward_to)

        # Save complaint
        complaint = Usercomplaint.objects.create(
            dpet_id=dept,
            user_id=user,
            com_id=com_type,
            com_des_id=com_desc,
            it_id=forward_user,
            email_id=email,  
            complain_Dt=timezone.now(),
            status='Pending'
        )
        complaint.save()
        return redirect('user_complaint_details')

    return render(request, 'addcomp2.html', {
        'departments': departments,
        'complaint_types': complaint_types,
        'it_team': it_team,
    })


def get_employees(request):
    dept_id = request.GET.get('dept_id')
    employees = User.objects.filter(department_id=dept_id)

    employee_options = '<option value="">Select Employee</option>'
    email_options = '<option value="">Select Email</option>'

    for emp in employees:
        employee_options += f'<option value="{emp.id}">{emp.employee_name}</option>'
        email_options += f'<option value="{emp.email_id}">{emp.email_id}</option>'

    return JsonResponse({'employees': employee_options, 'emails': email_options})


def get_employee_email(request):
    emp_id = request.GET.get('emp_id')
    employee = User.objects.get(id=emp_id)
    return JsonResponse({'email': employee.email_id})



def get_complaint_descriptions(request):
    com_id = request.GET.get('com_id')
    options = '<option value="">Select Complain Description</option>'

    if com_id:
        descriptions = Complaintdesc.objects.filter(complain_type_id=com_id, status='Active')
        for desc in descriptions:
            options += f'<option value="{desc.com_desc_id}">{desc.description}</option>'

    return JsonResponse({'options': options})

def delete_usercomplaint(request, id):
    complaint = get_object_or_404(Usercomplaint, pk=id)
    complaint.delete()
    return redirect('user_complaint_details') 


#def complain_reports(request) :
    #return render(request, 'compreports.html')



def complaint_reports(request):
    complaints = None  # Default to None
    from_date = request.GET.get('from_date')
    to_date = request.GET.get('to_date')

    if from_date and to_date:
        complaints = Usercomplaint.objects.filter(complain_Dt__date__range=[from_date, to_date]).order_by('-complain_Dt')

    context = {
        'complaints': complaints,
        'from_date': from_date,
        'to_date': to_date,
    }
    return render(request, 'compreports.html', context)



#def change_password(request) :
    #return render(request, 'changepassword.html')

def change_password(request):
    if request.method == 'POST':
        old_password = request.POST.get('old_password')
        new_password = request.POST.get('new_password')
        confirm_password = request.POST.get('confirm_password')

        if not request.user.check_password(old_password):
            messages.error(request, 'Old password is incorrect.')
        elif new_password != confirm_password:
            messages.error(request, 'New passwords do not match.')
        else:
            request.user.set_password(new_password)
            request.user.save()
            update_session_auth_hash(request, request.user)  # Keep user logged in
            messages.success(request, 'Password changed successfully.')
            return redirect('change-password')


    return render(request, 'changepassword.html')

def add_complain(request) :
    return render(request, 'addcomp2.html')


def insert_department(request):
    if request.method == 'POST':
        dname = request.POST.get('department_name')
        if dname:
            new_dept = Department(department_name=dname)  # no need to set status, it defaults to 'Active'
            new_dept.save()
            return redirect('department')  # your URL name
    #return render(request, 'department.html')


def logout_view(request):
    logout(request)
    messages.success(request, "You have been logged out successfully.")
    return redirect('admin-login')  


def view_complaints(request):
    it_id = request.session.get('itteam_id')

    if not it_id:
        return redirect('itteam-login')

    it_member = It_team.objects.get(it_id=it_id)

    if request.method == 'POST':
        selected_ids = request.POST.getlist('selected')

        for cid in selected_ids:
            complaint = Usercomplaint.objects.filter(
                user_c_id=cid,
                it_id=it_id,
                status='Pending'
            ).first()

            if complaint:
                now = timezone.now()
                complaint.status = 'Resolved'
                complaint.resolve_Dt = now.date()
                complaint.resolve_time = now.time()
                complaint.save()

    complaints = Usercomplaint.objects.filter(
        it_id=it_id
    ).order_by('-user_c_id')

    pending_count = complaints.filter(status='Pending').count()

    return render(request, 'viewcomplain.html', {
        'complaints': complaints,
        'pending_complaints': pending_count,
        'it_member': it_member
    })



# ✅ IT TEAM LOGIN – already good

def itteam_login(request):
    error = ''

    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        try:
            user = It_team.objects.get(
                username=username,
                status='Active'
            )

            if check_password(password, user.pssword):
                pass

            elif password == user.pssword:
                # Convert old plain-text password into a hash
                user.pssword = make_password(password)
                user.save(update_fields=['pssword'])

            else:
                error = 'Invalid username or password'
                return render(
                    request,
                    'loginitteam.html',
                    {'error': error}
                )

            request.session['itteam_id'] = user.it_id
            request.session['itteam_name'] = user.name

            return redirect('view-complaints')

        except It_team.DoesNotExist:
            error = 'Invalid username or password'

    return render(
        request,
        'loginitteam.html',
        {'error': error}
    )


# ✅ IT TEAM DASHBOARD – minor tweak (but optional)
def itteam_dashboard(request):
    it_id = request.session.get('itteam_id')
    if not it_id:
        return redirect('itteam-login')

    it_member = It_team.objects.get(it_id=it_id)
    pending_count = Usercomplaint.objects.filter(status='Pending').count()

    return render(request, 'viewcomplain.html', {
        'it_member': it_member,
        'pending_complaints': pending_count
    })


# ✅ EDIT PROFILE – already correct, just pass pending_count if needed

def edit_profile(request):
    it_id = request.session.get('itteam_id')

    if not it_id:
        return redirect('itteam-login')

    it_member = It_team.objects.get(it_id=it_id)

    pending_count = Usercomplaint.objects.filter(
        it_id=it_member,
        status='Pending'
    ).count()

    if request.method == 'POST':
        it_member.name = request.POST.get('name')
        it_member.username = request.POST.get('username')
        it_member.email_id = request.POST.get('email_id')
        it_member.mobile_no = request.POST.get('mobile_no')
        it_member.save()

        return redirect('edit-profile')

    return render(request, 'editprofile.html', {
        'it_member': it_member,
        'pending_complaints': pending_count
    })


# ✅ CHANGE PASSWORD – same fix as above

def change_passwords(request):
    it_id = request.session.get('itteam_id')

    if not it_id:
        return redirect('itteam-login')

    it_member = get_object_or_404(It_team, it_id=it_id)
    pending_count = Usercomplaint.objects.filter(
    it_id=it_id,
    status='Pending'
).count()
    if request.method == 'POST':
        old_password = request.POST.get('old_password', '')
        new_password = request.POST.get('new_password', '')
        confirm_password = request.POST.get('confirm_password', '')

        # Check old password (supports old plain-text accounts too)
        if not (
            check_password(old_password, it_member.pssword)
            or old_password == it_member.pssword
        ):
            return render(request, 'changepass.html', {
                'error': 'Old password is incorrect.',
                'it_member': it_member,
                'pending_complaints': pending_count
            })

        if not new_password:
            return render(request, 'changepass.html', {
                'error': 'New password cannot be empty.',
                'it_member': it_member,
                'pending_complaints': pending_count
            })

        if new_password != confirm_password:
            return render(request, 'changepass.html', {
                'error': 'New password and confirmation do not match.',
                'it_member': it_member,
                'pending_complaints': pending_count
            })

        # Hash and save the new password
        it_member.pssword = make_password(new_password)
        it_member.save(update_fields=['pssword'])

        return render(request, 'changepass.html', {
            'success': 'Password changed successfully!',
            'it_member': it_member,
            'pending_complaints': pending_count
        })

    return render(request, 'changepass.html', {
        'it_member': it_member,
        'pending_complaints': pending_count
    })