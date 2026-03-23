from django.shortcuts import render
def hello(request):
    return render(request,'demo/sample.html')

# Create your views here.
