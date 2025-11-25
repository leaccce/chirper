from django.shortcuts import render, redirect
from django.contrib.auth import login
from .forms import CustomUserCreationForm

from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate
from django.contrib.auth.forms import AuthenticationForm
from .forms import CustomUserCreationForm
from django.contrib import messages

def login_signup_view(request):
    # Initialize forms with prefixes to ensure unique input IDs (e.g., 'login-username' vs 'signup-username')
    login_form = AuthenticationForm(prefix='login')
    signup_form = CustomUserCreationForm(prefix='signup')
    
    # Default to showing the login tab
    active_tab = 'login'

    if request.method == 'POST':
        # CHECK: Did the user click the 'Sign Up' button?
        if 'action_signup' in request.POST:
            active_tab = 'signup'
            # Create a form instance with the submitted data to validate it
            form_with_data = CustomUserCreationForm(request.POST, prefix='signup')
            if form_with_data.is_valid():
                active_tab = 'login'
                user = form_with_data.save()
                messages.success(request, "Signup successful! You can now log in.")
                return redirect('login_signup') 
            else:   
                active_tab = 'signup' 
                # Get errors from the form with data
                for field, errors in form_with_data.errors.items():
                    for error in errors:
                        messages.error(request, f"{error}")
                # Re-initialize the form to clear the fields for the template
                signup_form = CustomUserCreationForm(prefix='signup')
            

        # CHECK: Did the user click the 'Log In' button?
        elif 'action_login' in request.POST:
            active_tab = 'login'
            login_form = AuthenticationForm(request, data=request.POST, prefix='login')
            if login_form.is_valid():
                user = login_form.get_user()
                login(request, user)
                return redirect('feed_page')
            else:
                active_tab = 'login'
                messages.error(request, "Invalid username or password.") 

    context = {
        'login_form': login_form,
        'signup_form': signup_form,
        'active_tab': active_tab
    }
    return render(request, 'loginsignup.html', context)