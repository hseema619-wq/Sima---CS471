
from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib import messages


# =====================================
# LAB 12 - TASK 1: USER REGISTRATION
# =====================================

def register(request):

    if request.method == 'POST':

        form = UserCreationForm(request.POST)

        if form.is_valid():

            form.save()

            messages.success(
                request,
                'You have successfully registered.'
            )

            return redirect('login')

        else:

            messages.error(
                request,
                'Registration failed. Please correct the errors.'
            )

    else:

        form = UserCreationForm()

    return render(
        request,
        'usermodule/register.html',
        {'form': form}
    )


# =====================================
# LAB 12 - TASK 2: USER LOGIN
# =====================================

def user_login(request):

    if request.method == 'POST':

        form = AuthenticationForm(
            request,
            data=request.POST
        )

        if form.is_valid():

            user = form.get_user()

            login(request, user)

            messages.success(
                request,
                'Login successful!'
            )

            next_url = request.GET.get('next')

            if next_url:
                return redirect(next_url)

            return redirect(
                '/books/lab11/task1/students/'
            )

        else:

            messages.error(
                request,
                'Invalid username or password.'
            )

    else:

        form = AuthenticationForm()

    return render(
        request,
        'usermodule/login.html',
        {'form': form}
    )


# =====================================
# LAB 12 - TASK 4: USER LOGOUT
# =====================================

def user_logout(request):

    logout(request)

    messages.success(
        request,
        'You have successfully logged out.'
    )

    return redirect('login')

