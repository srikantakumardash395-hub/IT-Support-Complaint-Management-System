from django.db import models

# admin login model
class Admin_login (models.Model):

    #id=models.AutoField(primary_key=True)
    Username=models.CharField(max_length=50)
    password=models.CharField(max_length=50)

# Department Model
class Department(models.Model):

    status = (
        ('Active' , 'Active'),
        ('Inactive' , 'Inactive'),
    )
    dept_id= models.AutoField(primary_key=True)
    department_name = models.CharField(max_length=100) 
    status = models.CharField(max_length=10, choices=status, default='Active')


    def _str_(self):
        return f'{self.department_name}'
    
# Userdetails model
class User(models.Model):
    
    department=models.ForeignKey(Department,on_delete=models.CASCADE)
    employee_name=models.CharField(max_length=100)
    user_ip=models.CharField(max_length=50)
    sys_name=models.CharField(max_length=50)
    mobile_no=models.BigIntegerField()
    email_id=models.EmailField(max_length=100,unique=True)

    def __str__(self):
        return f'{self.employee_name}{self.user_ip}{self.sys_name}{self.mobile_no}{self.email_id}'
    
#  IT Team model 
class It_team(models.Model):
    status = (
        ('Active' , 'Active'),
        ('Inactive' , 'Inactive'),
    )
     
    it_id=models.AutoField(primary_key=True)
    username=models.CharField(max_length=100)
    pssword=models.CharField(max_length=100)
    name=models.CharField(max_length=100)
    mobile_no=models.CharField(max_length=12, default=0)
    email_id = models.EmailField()

    status= models.CharField(max_length=10, choices=status, default='Active')

    def _str_(self):
        return f'{self.username}{self.pssword}{self.name}{self.mobile_no}{self.email_id}'

# complain t model
class Complainttype(models.Model):
    status = (
        ('Active' , 'Active'),
        ('Inactive' , 'Inactive'),
    )

    com_id=models.AutoField(primary_key=True)
    complain_type=models.CharField(max_length=100)
    status=models.CharField(max_length=10, choices=status, default='Active')
      
    def _str_(self):
        return f'{self.complain_type}'
    

# complain t description model   
class Complaintdesc(models.Model):
    status_choices = (
        ('Active', 'Active'),
        ('Inactive', 'Inactive'),
    )

    com_desc_id = models.AutoField(primary_key=True)
    complain_type = models.ForeignKey(Complainttype, on_delete=models.CASCADE)
    description = models.CharField(max_length=255)
    status = models.CharField(max_length=10, choices=status_choices, default='Active')

    def __str__(self):
        return self.description
    

# user complain model    
class Usercomplaint(models.Model):
    status = (
        ('Active' , 'Active'),
        ('Inactive' , 'Inactive'),
         ('Pending', 'Pending'),
        ('Resolved', 'Resolved'),
    ) 
    user_c_id=models.AutoField(primary_key=True)
    user_id=models.ForeignKey(User,on_delete=models.CASCADE,null=True,blank=True)
    dpet_id=models.ForeignKey(Department,on_delete=models.CASCADE,null=True,blank=True)
    com_id=models.ForeignKey(Complainttype,on_delete=models.CASCADE,null=True,blank=True)
    com_des_id=models.ForeignKey(Complaintdesc,on_delete=models.CASCADE,null=True,blank=True)
    it_id=models.ForeignKey(It_team,on_delete=models.CASCADE,null=True,blank=True)
    email_id = models.EmailField(max_length=100,)

    complain_Dt=models.DateTimeField(max_length=50)
    complain_timme = models.TimeField(auto_now_add=True)

    resolve_Dt = models.DateField(null=True, blank=True)
    resolve_time = models.TimeField(null=True, blank=True)
    
    status=models.CharField(max_length=10,choices=status, default='Active')

    def _str_(self):
        return f'{self.user_id}{self.dpet_id}{self.com_id}{self.com_des_id}{self.it_id} {self.email_id}{self.complain_Dt}{self.complain_timme}{self.resolve_Dt}{self.resolve_time}'