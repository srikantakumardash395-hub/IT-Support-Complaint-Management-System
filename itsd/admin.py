

from django.contrib import admin
from .models import Admin_login, Department ,User ,It_team , Complainttype , Complaintdesc, Usercomplaint


admin.site.register(Admin_login)
admin.site.register(Department)
admin.site.register(User)
admin.site.register(It_team)
admin.site.register(Complainttype)
admin.site.register(Complaintdesc)
admin.site.register(Usercomplaint)


