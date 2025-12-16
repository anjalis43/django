from newapps import views
from django.urls import path

urlpatterns=[
path('',views.home),
path('register',views.register),
path('teachers',views.teachers),
path('logins',views.logins),
path('admins',views.admins,name='admins'),
path('teacherhome',views.teacherhome,name='teacherhome'),
path('studenthome',views.studenthome,name='studenthome'),
path('viewstudent',views.viewstudent,name='viewstudent'),
path('viewteacher',views.viewteacher,name='viewteacher'),
path('view_student_admin',views.view_student_admin,name='view_student_admin'),
path('view_teacher_admin',views.view_teacher_admin,name='view_teacher_admin'),
path('approvestud/<int:id>',views.approvestud,name='approvestud'),
path('deletestudent/<int:id>',views.deletestudent,name='deletestudent'),
path('editstudentprofile',views.editstudentprofile,name='editstudentprofile'),
path('updatestudent/<int:id>',views.updatestudent,name='updatestudent'),
path('editteacherprofile',views.editteacherprofile,name='editteacherprofile'),
path('updateteacher/<int:id>',views.updateteacher,name='updateteacher'),
path('logouts',views.logouts,name='logouts'),
path('index',views.index,name='index')



]