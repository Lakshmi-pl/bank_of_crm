from django.shortcuts import render, redirect, get_object_or_404
from . forms import CreateUserForm, LoginForm, CreateRecordForm, UpdateRecordForm
from django.contrib.auth.models import auth
from django.contrib.auth import authenticate
from django.contrib.auth.decorators import login_required
from . models import Record
from django.contrib import messages

from django.http import HttpResponse 

#Home Page

def home(request):
    #return HttpResponse('Hello Lakshmi')

    return render(request, 'accounts/index.html')


#Register Page
def register(request):
    form = CreateUserForm()
    if request.method == "POST":
        form = CreateUserForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Account created successfully!")
            return redirect('my-login')
    context ={'form':form}
    return render(request, 'accounts/register.html',context=context)      
 


# - Login a user

def my_login(request):

    form = LoginForm()

    if request.method == "POST":

        form = LoginForm(request, data=request.POST)

        if form.is_valid():

            username = request.POST.get('username')
            password = request.POST.get('password')

            user = authenticate(request, username=username, password=password)

            if user is not None:

                auth.login(request, user)

                return redirect("dashboard")

    context = {'form':form}
 
    return render(request, 'accounts/my-login.html', context=context) 

# Dashboard

@login_required(login_url='my-login')
def dashboard(request):

    my_records=Record.objects.all()
    context={'records':my_records}

    return render(request, 'accounts/dashboard.html', context=context)



# Creare or add a record


@login_required(login_url='my-login')
def create_record(request):

    form = CreateRecordForm()

    if request.method == "POST":

        form = CreateRecordForm(request.POST)

        if form.is_valid():

            form.save()

            messages.success(request, "Your record was created!")

            return redirect("dashboard")

    context = {'form': form}

    return render(request, 'accounts/create-record.html', context=context)

# Upating a record

""" @login_required(login_url='my-login')
def update_record(request, pk):
    record= Record.objects.get(id=pk)
    form = UpdateRecordForm(instance=record)
    if request.method == 'POST':
        form = UpdateRecordForm(request.POST, instance=record )
        if form.is_valid():
            form.save()
            return redirect("dashboard")
        context={'form':form}
        return render(request, 'accounts/update-record.html', context=context) """
@login_required(login_url='my-login')
def update_record(request, pk):
    # Safely get the record or return a 404
    record = get_object_or_404(Record, id=pk)

    if request.method == 'POST':
        form = UpdateRecordForm(request.POST, instance=record)
        if form.is_valid():
            form.save()
            messages.success(request, "Your record was updated!")
            return redirect('dashboard')  # Make sure 'dashboard' is a valid URL name
        else:
            # If the form is invalid, re-render with errors
            return render(request, 'accounts/update-record.html', {'form': form, 'record': record})
    else:
        # GET request: pre-fill the form
        form = UpdateRecordForm(instance=record)

    # Always return render for non-POST
    return render(request, 'accounts/update-record.html', {'form': form, 'record': record})



# View a singular record

@login_required(login_url='my-login')
def singular_record(request, pk):

    all_records = Record.objects.get(id=pk)

    context = {'record':all_records}

    return render(request, 'accounts/view-record.html', context=context)



# Deleting a Record

@login_required(login_url='my-login')
def delete_record(request, pk):

    record = Record.objects.get(id=pk)

    record.delete()
    messages.success(request, "Your record was deleted!")

    return redirect("dashboard")


    



# User Logout

def user_logout(request):
    auth.logout(request)
    messages.success(request, "Logout success!")


    return redirect("my-login")
  