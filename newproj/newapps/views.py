from django.shortcuts import render,HttpResponse,redirect
from.models import Student,User,Teacher
from django.contrib.auth import authenticate,login,logout

# Create your views here.

def home(request):
    return render(request,"home.html")
def register(request):
    if request.method=="POST":
        firstname=request.POST['firstname']
        lastname=request.POST['lastname']
        email=request.POST['email']
        address=request.POST['address']
        phone_number=request.POST['phone_number']
        guardian=request.POST['guardian']
        username=request.POST['username']
        password=request.POST['password']
        newuser=User.objects.create_user(first_name=firstname,last_name=lastname,email=email,address=address,
                                         phone_number=phone_number,
                                         username=username,password=password,usertype='student',is_active=False)
        newuser.save()
        x=Student.objects.create(student_id=newuser,guardian=guardian)
        x.save()
        return HttpResponse("<script>alert('registration successfully');window.location='http://127.0.0.1:8000/register';</script>")
    else:
        return render(request,'register.html')
    

def teachers(request):
    if request.method=="POST":
        firstname=request.POST['firstname']
        lastname=request.POST['lastname']
        email=request.POST['email']
        address=request.POST['address']
        phone_number=request.POST['phone_number']
        salary=request.POST['salary']
        experience=request.POST['experience']
        username=request.POST['username']
        password=request.POST['password']
        newuser=User.objects.create_user(first_name=firstname,last_name=lastname,email=email,address=address,
                                     phone_number=phone_number,
                                     username=username,password=password,usertype='teacher',is_staff=True,is_active=True)
        newuser.save()
        x=Teacher.objects.create(teacher_id=newuser,salary=salary,experience=experience)
        x.save()
        return HttpResponse("registration successfull")
    else:


       return render(request,"teacherreg.html")
    

def admins(request):
    return render(request,"admin.html")
def teacherhome(request):
    return render(request,'teacher.html')
def studenthome(request):
    return render(request,'student.html')

def logins(request):
    if request.method=="POST":
        username=request.POST["username"]
        password=request.POST["password"]
        userpass=authenticate(request,username=username,password=password)
        if userpass is not None and userpass.is_superuser==1:
            return redirect("admins")
        elif userpass is not None and userpass.is_staff==1:
            login(request,userpass)
            request.session['teacher_id']=userpass.id
            return redirect("teacherhome")
        elif userpass is not None and userpass.is_active==1:
            login(request,userpass)
            request.session["student_id"]=userpass.id
            return redirect("studenthome")
        else:
            return HttpResponse("invalid login")
    else:
        return render(request,"login.html")

def view_student_admin(request):
    view=Student.objects.select_related('student_id').all()
    return render(request,'adminviewstudent.html',{'data':view}) 

def view_teacher_admin(request):
    view=Teacher.objects.select_related('teacher_id').all()
    return render(request,'adminviewteacher.html',{'data':view}) 

def viewstudent(request):
    x=Student.objects.all()
    return render(request,'adminviewstudent.html',{'data':x})
def viewteacher(request):
    x=Teacher.objects.all()
    return render(request,'adminviewteacher.html',{'data':x})


def approvestud(request,id):
    stud=Student.objects.select_related("student_id").get(id=id)
    stud.student_id.is_active=True
    stud.student_id.save()
    return redirect("view_student_admin")
def deletestudent(request,id):
    stud=Student.objects.select_related('student_id').get(id=id)
    stud.student_id.delete()
    return redirect('viewstudent')

def editstudentprofile(request):
    stud=request.session.get('student_id')
    student=Student.objects.get(student_id_id=stud)
    user=User.objects.get(id=stud)
    return render(request,'updatestudent.html',{'view':student,'data':user})


def updatestudent(request,id):
    if request.method=='POST':
        stud=Student.objects.get(id=id)
        uid=stud.student_id_id
        user=User.objects.get(id=uid)
        user.first_name=request.POST["first_name"]
        user.last_name=request.POST["last_name"]
        user.email=request.POST["email"]
        user.address=request.POST["address"]
        user.phone_number=request.POST["phone_number"]
        user.save()
        stud.guardian=request.POST["guardian"]
        stud.save()
        return redirect(view_student_admin)
    
def editteacherprofile(request):
    teach=request.session.get('teacher_id')
    teacher=Teacher.objects.get(teacher_id_id=teach)
    user=User.objects.get(id=teach)
    return render(request,'updateteacher.html',{'view':teacher,'data':user})


def updateteacher(request,id):
    if request.method=='POST':
        teach=Teacher.objects.get(id=id)
        uid=teach.teacher_id_id
        user=User.objects.get(id=uid)
        user.first_name=request.POST["first_name"]
        user.last_name=request.POST["last_name"]
        user.email=request.POST["email"]
        user.address=request.POST["address"]
        user.phone_number=request.POST["phone_number"]
        user.save()
        teach.salary=request.POST["salary"]
        teach.experience=request.POST["experience"]
        teach.save()
        return redirect(view_teacher_admin)
    

def logouts(request):
    if "student_id" in request.session:
        del request.session['student_id']
    else:
        if "teacher_id" in request.session:
            del request.session['teacher_id']
    logout(request)
    return redirect(logins)

def index(request):
    return render(request,'index.html')
