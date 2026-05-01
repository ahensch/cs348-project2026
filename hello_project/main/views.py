from django.shortcuts import render, get_object_or_404, redirect
from django.db import transaction
from .models import Person, PledgeSemester
from .forms import PersonForm, PledgeSemesterForm


def member_list(request):
    members = Person.objects.select_related('pledge_semester').all()
    return render(request, 'main/members.html', {'members': members})


@transaction.atomic
def member_add(request):
    if request.method == 'POST':
        form = PersonForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('member_list')
    else:
        form = PersonForm()
    return render(request, 'main/member_form.html', {'form': form, 'action': 'Add'})


@transaction.atomic
def member_edit(request, pk):
    person = get_object_or_404(Person, pk=pk)
    if request.method == 'POST':
        form = PersonForm(request.POST, instance=person)
        if form.is_valid():
            form.save()
            return redirect('member_list')
    else:
        form = PersonForm(instance=person)
    return render(request, 'main/member_form.html', {'form': form, 'action': 'Edit'})


@transaction.atomic
def member_delete(request, pk):
    person = get_object_or_404(Person, pk=pk)
    if request.method == 'POST':
        person.delete()
        return redirect('member_list')
    return render(request, 'main/confirm_delete.html', {'person': person})


def semester_list(request):
    semesters = PledgeSemester.objects.all()
    return render(request, 'main/semesters.html', {'semesters': semesters})


@transaction.atomic
def semester_add(request):
    if request.method == 'POST':
        form = PledgeSemesterForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('semester_list')
    else:
        form = PledgeSemesterForm()
    return render(request, 'main/semester_form.html', {'form': form, 'action': 'Add'})


@transaction.atomic
def semester_edit(request, pk):
    semester = get_object_or_404(PledgeSemester, pk=pk)
    if request.method == 'POST':
        form = PledgeSemesterForm(request.POST, instance=semester)
        if form.is_valid():
            form.save()
            return redirect('semester_list')
    else:
        form = PledgeSemesterForm(instance=semester)
    return render(request, 'main/semester_form.html', {'form': form, 'action': 'Edit'})


@transaction.atomic
def semester_delete(request, pk):
    semester = get_object_or_404(PledgeSemester, pk=pk)
    if request.method == 'POST':
        semester.delete()
        return redirect('semester_list')
    return render(request, 'main/confirm_delete.html', {'semester': semester})


def roster_report(request):
    status_filter   = request.GET.get('status', '')
    semester_filter = request.GET.get('semester', '')

    members = Person.objects.select_related('pledge_semester').all()

    if status_filter:
        members = members.filter(status=status_filter)
    if semester_filter:
        members = members.filter(pledge_semester__id=semester_filter)

    total        = members.count()
    pledge_count = members.filter(status='Pledge').count()
    active_count = members.filter(status='Active').count()
    semesters    = PledgeSemester.objects.all()

    context = {
        'members':         members,
        'semesters':       semesters,
        'status_filter':   status_filter,
        'semester_filter': semester_filter,
        'total':           total,
        'pledge_count':    pledge_count,
        'active_count':    active_count,
    }
    return render(request, 'main/report.html', context)