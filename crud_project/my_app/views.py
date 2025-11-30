from django.shortcuts import render,redirect
from .models import Student
from django.contrib import messages
from datetime import datetime,timedelta
from django.db.models import Q
from django.core.mail import send_mail,EmailMessage
from django.template.loader import render_to_string
# Create your views here.
def home(request):
    searched=request.GET.get('searched')
    if searched:
        data=Student.objects.filter(Q(name__icontains=searched)|Q(age__icontains=searched)|Q(message__icontains=searched))
        data=data.filter(is_delete=False)
    else:
        data=Student.objects.filter(is_delete=False)    
    # if searched:
    #     data=Student.objects.filter(name__icontains=searched)
    #     data=data.filter(is_delete=False)
    # else:
    #     data=Student.objects.filter(is_delete=False)


    # data=Student.objects.all()
    # data=Student.objects.filter(is_delete=False)
    return render(request,'my_app/home.html',{'data':data})
def about(request):
    return render(request,'my_app/about.html')
def form(request):
    if request.method == 'POST' or request.FILES:
        name=request.POST['name']
        age=request.POST['age']
        image=request.FILES.get('image')
        email=request.POST['email']
        message=request.POST['message']
        if int(age)>100 or int(age)<0:
            messages.error(request,'age must be between 0 and 100')
            return redirect('form')
        try:
            # Student.objects.create(name=name,age=age,email=email,message=message)  
            #full clean garda yesari mildaina theyo
            user=Student(name=name,age=age,email=email,message=message,image=image)
            user.full_clean()
            user.save()

            # subject='Django Training'
            # message='welcome to our training alpha batch!!!'
            # from_email='karkisaurab0@gmail.com'
            # recipient_list=[email,'karkisaurab0@gmail.com']
            # send_mail(subject,message,from_email,recipient_list)

            subject='Django Training'
            message=render_to_string('my_app/email_msg.html',{'name':name,'date':datetime.now()})
            from_email='karkisaurab0@gmail.com'
            recipient_list=[email,'karkisaurab0@gmail.com']
            send_mail(subject,message,from_email,recipient_list,html_message=render_to_string('my_app/email_msg.html',{'name':name,'date':datetime.now()}))

            # subject='Django Training'
            # message=''
            # from_email='karkisaurab0@gmail.com'
            # recipient_list=[email,'karkisaurab0@gmail.com']
            # mail_attach=EmailMessage(subject,message,from_email,recipient_list)
            # mail_attach.attach_file('Email.pdf')
            # mail_attach.send(fail_silently=True)

            messages.success(request,'email sent succesfully!!!')
        except Exception as e:
            messages.error(request,f'Error:{str(e)}') 
            return redirect('form')   
        messages.success(request,'your form submitted succesfully!!!')
        return redirect('form')
    return render(request,'my_app/form.html')

def delete_data(request,id):
    data=Student.objects.get(id=id)
    # data.delete()
    data.is_delete=True
    data.delete_time=datetime.now()
    data.save()
    return redirect('home')

def update(request,id):
    # edit=Student.objects.get(id=id)
    # if request.method == 'POST' or request.FILES:
    #     name=request.POST['name']
    #     age=request.POST['age']
    #     email=request.POST['email']
    #     message=request.POST['message']
    #     image=request.FILES.get('image')

    #     edit.name=name
    #     edit.age=age
    #     edit.email=email
    #     edit.message=message
    #     if image:
    #         edit.image=image
    #     edit.save()
    #     return redirect('home')
    edit=Student.objects.get(id=id)
    if request.method == 'POST' or request.FILES:
        edit.name=request.POST['name']
        edit.age=request.POST['age']
        edit.email=request.POST['email']
        edit.message=request.POST['message']
        image=request.FILES.get('image')
        if image:
            edit.image=image
        edit.save()
        return redirect('home')


    return render(request,'my_app/update.html',{'edit':edit})


def trash(request):
    trashs=Student.objects.filter(is_delete=True)
    var=datetime.now()-timedelta(minutes=1)
    v=Student.objects.filter(delete_time__lt=var)
    v.delete()
    return render(request,'my_app/trash.html',{'trashs':trashs})

def restore(request,id):
    data=Student.objects.get(id=id)
    data.is_delete=False
    data.save()
    messages.success(request,'data restore successfully!!!')
    return redirect('home')