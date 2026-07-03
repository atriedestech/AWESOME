

from django.shortcuts import render
from .models import Post
from django.forms import ModelForm

# Create your views here.
def home_view(request):
    posts = Post.objects.all()
    return render(request,'a_posts/home.html',{'posts':posts})
class PostCreateForm(ModelForm):
    class Meta:
        model = Post
        fields = '__all__'

def post_create_view(request):
    form =PostCreateForm()
    return render(request, 'a_posts/post_create.html')





