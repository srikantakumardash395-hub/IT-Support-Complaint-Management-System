from django.shortcuts import redirect

def itteam_logout(request):
    request.session.flush()  # This clears all session data (logs out the user)
    return redirect('itteam-login')  # Redirect to IT team login page
