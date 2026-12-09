from django.http import HttpResponse
from django.shortcuts import render

#from django.http import HttpResponse

def home(request):
    return HttpResponse("""
    <h1>Welcome to SkillPath 🚀</h1>
    <p>Your skill journey starts here!</p>
    <a href='/admin/'>Go to Admin</a>
    """) 
