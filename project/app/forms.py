from django import forms
from .models import Student
from django.core.exceptions import ValidationError

# class RegistrationForm(forms.Form):
#     Name = forms.CharField(max_length=50)
#     Email = forms.EmailField()
#     Contect = forms.IntegerField()
#     Image = forms.FileField()
#     Resume = forms.FileField()

class RegisterationForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = '__all__'
    
    Name = forms.CharField(required=False)
    Email = forms.EmailField(required=False)
    Contect =  forms.IntegerField(required=False)
    Image = forms.ImageField(required=False)
    Resume = forms.FileField(required=False)
    
    
    def clean_Name(self):
        Name= self.cleaned_data.get('Name')
        print(Name)
        print(type(Name))
        if len(Name)==0:
            raise ValidationError("Name field cannot be Empty.")
        
        elif Name.isdigit():
            raise ValidationError("Name should not contain numbers.")
        
        elif Name[0].isdigit():
            raise ValidationError("Name should not start with a number.")

        elif not (Name.isalpha() and len(Name)<20 and len(Name)>3):
            raise ValidationError("Name should only contain letters and in between 4 to 20 letters")
        
        return Name
    
    def clean_Email(self):
        Email = self.cleaned_data.get('Email')
        print(Email)
        print(type(Email))
        if len(Email)==0:
            raise ValidationError("Email cannot be Empty.")
        
        elif Email[0].isdigit():
            raise ValidationError("Email should not start with a number.")

        elif not Email.lower().endswith(('@gmail.com','@yahoo.com')):
            raise ValidationError("Only gmail and yahoo addresses r allowed.")
        
        return Email

#     def clean(self):
#         cleaned_data = super().clean()

#         name = cleaned_data.get('Name')
#         email = cleaned_data.get('Email')
#         contect =  cleaned_data.get('Contect')
#         image = cleaned_data.get('Image')
#         resume = cleaned_data.get('Resume')

#         if not name:
#             self.add_error('Name',"Please enter your name")
#         elif not name.replace(" ","").isalpha():
#             self.add_error('Name',"Name should be character")
        
#         if not email:
#             self.add_error('Email',"please enter email ")
#         elif not email.lower().endswith(("@gmail.com","@yahoo.com")):
#             self.add_error('Email', "Only gmail and yahoo addresses are allowed.")
        
#         if not contect:
#             self.add_error('Contect',"please fill your contact detail ")
#         elif not len(str(contect)) == 10:
#             self.add_error('Contect',"contect should be 10 digit")

#         if image:
#             if image.size > 2 * 1024 * 1024:
#                 self.add_error('Image',"Image size should be less then 2 MB")
#             elif not image.name.lower().endswith((".jpg",".png")):
#                 self.add_error('Resume',"only support jpg and png")
#         else:
#             self.add_error('Image',"please upload your image")
        
#         if resume:
#             if resume.size > 5 * 1024 * 1024:
#                 self.add_error('Resume',"resume shuld be less then 5 MB")
#         else:
#             self.add_error('Resume',"please upload your resume")

    
        

class LoginForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ['Email', 'Contect']

    Email = forms.EmailField(required=False)
    Contect = forms.IntegerField(required=False)

    def clean(self):
        print( super().clean())

        cleaned_data = super().clean()
        email = cleaned_data.get('Email')
        contect = cleaned_data.get('Contect')

        if not email:
            self.add_error('Email',"please enter email ")
        elif not email.lower().endswith(("@gmail.com","@yahoo.com")):
            self.add_error('Email', "Only gmail and yahoo addresses are allowed.")
        
        if not contect:
            self.add_error('Contect',"please fill your contect detail ")
        elif not len(str(contect)) == 10:
            self.add_error('Contect',"contect should be 10 digit")