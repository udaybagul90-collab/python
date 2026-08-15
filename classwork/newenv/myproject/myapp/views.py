from django.shortcuts import render
from myapp.models import *
# Create your views here.
def index(request):
    if request.method == 'POST':

        name = request.POST['name']
        phone = request.POTST["phone"]
        course = request.POTST["course"]
        age = request.POTST["age"]

        student.object.create(
            name=name,
            phone=phone,
            course=course,
            age=age
        )

    return render(request,"index.html")

                    