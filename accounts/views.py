from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .forms import CustomUserCreationForm
from .models import User

def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        
        if user is not None:
            if user.status == 'pending':
                messages.warning(request, '⏳ حسابك قيد المراجعة')
                return render(request, 'accounts/pending.html')
            
            elif user.status == 'rejected':
                messages.error(request, '❌ تم رفض حسابك')
                return redirect('login')
            
            elif user.status == 'approved':
                login(request, user)
                
                # ⭐⭐ التصحيح هنا! ⭐⭐
                if user.role == 'admin':
                    return redirect('admin_dashboard')  # /evaluations/admin/dashboard/
                else:
                    return redirect('evaluator_dashboard')  # /accounts/dashboard/ ⬅️ هذا الصحيح!
        else:
            messages.error(request, '❌ بيانات الدخول غير صحيحة')
    
    return render(request, 'accounts/login.html')

def register_view(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            messages.success(request, '✅ تم إرسال طلبك للإدارة')
            return render(request, 'accounts/pending.html')
    else:
        form = CustomUserCreationForm()
    
    return render(request, 'accounts/register.html', {'form': form})

@login_required
def logout_view(request):
    logout(request)
    return redirect('login')

@login_required
def evaluator_dashboard(request):
    evaluations = request.user.evaluations.all()
    return render(request, 'evaluations/evaluator_dashboard.html', {'evaluations': evaluations})

def pending_view(request):
    return render(request, 'accounts/pending.html')