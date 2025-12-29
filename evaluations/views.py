from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils import timezone
from .models import Evaluation
from accounts.models import User
from .forms import EvaluationForm

@login_required
def create_evaluation(request):
    if request.user.role != User.Role.EVALUATOR:
        return redirect('admin_dashboard')
    
    if request.method == 'POST':
        form = EvaluationForm(request.POST)
        if form.is_valid():
            evaluation = form.save(commit=False)
            evaluation.evaluator = request.user
            evaluation.save()
            messages.success(request, '✅ تم إرسال التقييم بنجاح')
            return redirect('evaluator_dashboard')
    else:
        form = EvaluationForm()
    
    return render(request, 'evaluations/create.html', {'form': form})

@login_required
def admin_dashboard(request):
    if request.user.role != User.Role.ADMIN:
        return redirect('evaluator_dashboard')
    
    # التقييمات المعلقة
    pending_evaluations = Evaluation.objects.filter(status=Evaluation.Status.PENDING)
    
    # المستخدمين المعلقين
    pending_users = User.objects.filter(status=User.Status.PENDING, role=User.Role.EVALUATOR)
    
    return render(request, 'evaluations/admin_dashboard.html', {
        'pending_evaluations': pending_evaluations,
        'pending_users': pending_users,
    })

@login_required
def review_evaluation(request, pk, action):
    if request.user.role != User.Role.ADMIN:
        return redirect('evaluator_dashboard')
    
    evaluation = get_object_or_404(Evaluation, pk=pk)
    
    if action == 'approve':
        evaluation.status = Evaluation.Status.APPROVED
        messages.success(request, f'✅ تمت الموافقة على التقييم #{evaluation.id}')
    elif action == 'reject':
        evaluation.status = Evaluation.Status.REJECTED
        messages.warning(request, f'❌ تم رفض التقييم #{evaluation.id}')
    
    evaluation.reviewed_by = request.user
    evaluation.reviewed_at = timezone.now()
    evaluation.save()
    
    return redirect('admin_dashboard')

@login_required
def review_user(request, pk, action):
    if request.user.role != User.Role.ADMIN:
        return redirect('evaluator_dashboard')
    
    user = get_object_or_404(User, pk=pk)
    
    if action == 'approve':
        user.status = User.Status.APPROVED
        messages.success(request, f'✅ تمت الموافقة على حساب {user.username}')
    elif action == 'reject':
        user.status = User.Status.REJECTED
        messages.warning(request, f'❌ تم رفض حساب {user.username}')
    
    user.save()
    return redirect('admin_dashboard')
def dashboard(request):
    return render(request, 'admin/dashboard.html')