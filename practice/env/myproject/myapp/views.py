from django.shortcuts import render
import razorpay
from django.http import HttpRequest, JsonResponse

# Create your views here.
def index(request):
    return render(request,"index.html")

def payment(request):
    amt = int(request.GET['amt'])

    client = razorpay.Client(auth=("rzp_test_TDH8ojwqk18S1G", "oN5wn7J4vhDT0BuGFzNGitwh"))

    data = { "amount": amt*100, "currency": "INR", "receipt": "order_rcptid_11" }
    payment = client.order.create(data=data) 
    print (payment)
    return JsonResponse(payment)

