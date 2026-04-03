from django.shortcuts import render,redirect
from .models import *
from django.http import HttpResponse
from django.contrib.auth.models import User,auth
from django.contrib.auth.decorators import login_required
from .forms import *



def home(request):
    x = Prdouct.objects.all()
    cat = Category.objects.all()
    return render (request,'home.html',{'con':x,'cat':cat})
   


def register(request):
    if request.method=="POST":
        u = request.POST['uname']
        f = request.POST['fname']
        l = request.POST['lname'] 
        e = request.POST['email'] 
        p1 = request.POST['psw1'] 
        p2 = request.POST['psw2']
        if User.objects.filter(username=u).exists() or User.objects.filter(email=e).exists():
            return render (request,'register.html',{'er' : 'username/email id already taken'})
        elif p1==p2:
            User.objects.create_user(username=u,first_name=f,last_name=l,email=e,password=p1)
            return render(request,'home.html',{'er' : 'user created'})
    else:
        return render (request,'register.html')
        
def login(request):
    if request.method == "POST":
        u = request.POST['uname']
        p = request.POST['psw']
        x = auth.authenticate( username = u, password = p)
        if x:
            auth.login(request,x)
            return redirect('/')
        else:
            return render(request, 'login.html', {'er': 'invalid credentials'})
    else:
        return render (request,'login.html')
    
def logout(request):
    auth.logout(request)
    return redirect('/login')

def addproduct(request):
    if request.method == 'POST':
        f = ProductForm(request.POST,request.FILES)
        if f.is_valid():
            a=f.save(commit=False)
            a.us = request.user
            a.save()
            return redirect('/')
    else:
        
        x = ProductForm()
        return render (request,'addproduct.html',{'fm':x})

def editfn(request,eid):
    if request.method == 'POST':
        a = Prdouct.objects.get(id=eid)
        f = ProductForm(request.POST,request.FILES,instance=a)
        if f.is_valid():
            f.save()            
            return redirect('/')
    else:
        a = Prdouct.objects.get(id=eid)
        if a.us ==request.user:
            x = ProductForm(instance=a)
            return render(request,'editproduct.html',{'fm':x})
        else:
            return render (request,'error.html')
    
def deletepd(request,did):
    x = Prdouct.objects.get(id=did)
    x.delete()
    return redirect('/')
    
def category(request):
    x = Category.objects.all()
    return render(request,'base.html',{'cat':x})

def detailspage(request,deid):
    x = Prdouct.objects.get(id=deid)
    
    return render(request,'detailspage.html',{'dts':x})
def categoryfn(request,cid):
    x = Prdouct.objects.filter(cat=cid)
    y =  Category.objects.all()
    return render(request,'category.html',{'cata':x,'cat':y})

    
def searchfn(request):
    x=request.GET['abc']
    y= Prdouct.objects.filter(name__icontains=x)
    return render(request,'home.html',{'pro':y})
    

def userprofile(request):
    y= request.user
    x = Prdouct.objects.filter(us=y)
    return render (request,'userprofile.html',{'data':x})
