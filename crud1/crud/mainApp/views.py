from django.shortcuts import render,HttpResponseRedirect
from .models import Empolyee
from django.contrib import messages

# Create your views here.
def homePage(request):
    data=Empolyee.objects.all()
    return render(request,"index.html",{"Data":data})

def addPage(request):
    if(request.method=="POST"):
        e=Empolyee()
        e.name = request.POST.get('name')
        e.email = request.POST.get('email')
        e.salary = request.POST.get('salary')
        e.city = request.POST.get('city')
        e.state = request.POST.get('state')
        e.save()

        messages.success(request,"Empolyee added successfully!")
        return HttpResponseRedirect("/")
    

    return render(request,"add.html")
def updatePage(request,num):
    data = Empolyee.objects.get(id=num)
    if(request.method=="POST"):
        data.name = request.POST.get('name')
        data.email = request.POST.get('email')
        data.salary = request.POST.get('salary')
        data.city = request.POST.get('city')
        data.state = request.POST.get('state')
        data.save()
        messages.success(request,"Empolyee updated successfully!")
        return HttpResponseRedirect("/")
    return render(request,"update.html",{"Data":data})



def deletePage(request,num):
    data = Empolyee.objects.get(id=num)
    data.delete()
    messages.success(request,"Empolyee deleted successfully!")
    return HttpResponseRedirect("/")