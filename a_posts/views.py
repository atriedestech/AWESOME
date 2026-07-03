from django.shortcuts import redirect, render
from .models import Post
from django.forms import ModelForm
from django import forms
from bs4 import BeautifulSoup
import requests
from django.contrib import messages

# Create your views here.
def home_view(request):
    posts = Post.objects.all()
    return render(request,'a_posts/home.html',{'posts':posts})

class PostCreateForm(ModelForm):
    class Meta:
        model = Post
        fields = ['url','body']
        labels={
            'body': 'Caption',
        }
        widgets = {
            'body': forms.Textarea(attrs={'rows': 3,'placeholder': 'Write a caption...','class':'font1 text-4xl'}),
            'url': forms.URLInput(attrs={'placeholder': 'Add url ...'}),
        }

def post_create_view(request):
    form = PostCreateForm()

    if request.method == 'POST':
        form = PostCreateForm(request.POST) 
        if form.is_valid():
            post = form.save(commit=False)

            try:
                headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'}
                website = requests.get(form.cleaned_data['url'], headers=headers)
                sourcecode = BeautifulSoup(website.content, 'html.parser')

                find_image = sourcecode.select('meta[content^="https://live.staticflickr.com/"]')
                image = find_image[0]['content']
                post.image = image

                find_title = sourcecode.select('h1.photo-title')
                title = find_title[0].text.strip()
                post.title = title
                
                find_artist = sourcecode.select('a.owner-name')
                artist = find_artist[0].text.strip()
                post.artist = artist

                post.save()
                return redirect('home')
            
            except Exception:
                messages.error(request, 'Please add a valid Flickr image url')
            
    return render(request, 'a_posts/post_create.html', {'form':form})