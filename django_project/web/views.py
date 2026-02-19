from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Employee

# Create your views here.
def home(request):
    employees = Employee.objects.all()
    return render(request, 'home.html', {'employees': employees}) 

def add_emp(request):
    if request.method == 'POST':
        # Get form data from POST request
        name = request.POST.get('name')
        age = request.POST.get('age')
        department = request.POST.get('department')
        city = request.POST.get('city')
        notify = request.POST.get('notify') == 'on'
        
        # Create and save employee to database
        employee = Employee(
            name=name,
            age=age,
            department=department,
            city=city,
            notify=notify
        )
        employee.save()
        
        messages.success(request, f'Employee {name} added successfully!')
        return redirect('home')

    return render(request, 'add_emp.html')    

def update_emp(request, pk):
    employee = get_object_or_404(Employee, pk=pk)
    if request.method == 'POST':
        name = request.POST.get('name')
        age = request.POST.get('age')
        department = request.POST.get('department')
        city = request.POST.get('city')
        notify = request.POST.get('notify') == 'on'

        employee.name = name
        employee.age = age
        employee.department = department
        employee.city = city
        employee.notify = notify
        employee.save()

        messages.success(request, f'Employee {employee.name} updated successfully!')
        return redirect('home')

    return render(request, 'update_emp.html', {'employee': employee})

def delete_emp(request, pk):
    # Note: deleting on GET for convenience since home uses a direct link with JS confirm.
    employee = get_object_or_404(Employee, pk=pk)
    employee.delete()
    messages.success(request, f'Employee {employee.name} deleted successfully!')
    return redirect('home')