from django.shortcuts import render
from .forms import RegisterationForm,LoginForm
from .models import Student
# Create your views here.
def landingpage(request):
    return render(request, 'landing.html')

def register(request):
    if request.method == 'POST':
        form = RegisterationForm(request.POST, request.FILES)

        if form.is_valid():
            # n = request.POST.get('Name')
            # e = request.Post.get('Email')
            # c = request.POST.get('Contect')
            # i = request.FILES.get('Image')
            # r = request.FILES.get('Resume')
            # n = form.cleaned_data['Name']
            # e = form.cleaned_data.get('Email')
            # c = form.cleaned_data['Contect']
            # i = form.cleaned_data['Image']
            # r = form.cleaned_data['Resume']
            # print(n,e,c,i,r)
            # Student.objects.create(Name=n,Email=e,Contect=c,Image=i,Resume=r)
            # if (n.replace(' ','')).isalpha():
            #     form.save()
            # else:
            #     print("name is not alphabat")

            form.save()
            return render(request,'register.html')

        return render(request,'register.html',{"form":form})
    # form = RegistrationForm()
    # print(form)
    context = {}
    context['form'] = RegisterationForm()
    return render(request, 'register.html',context)

def login(request):
    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            email = form.cleaned_data.get('Email')
            contect = form.cleaned_data.get('Contect')
            print(email, contect)
            print(form.errors)
            
        return render(request, 'register.html', {'login_form': form})
    else:
        form = LoginForm()
    return render(request, 'register.html', {'login_form': form,"show_login_form":"show_login_form"})
