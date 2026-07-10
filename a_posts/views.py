from django.shortcuts import redirect, render, get_object_or_404
from .models import Post
from .forms import *
from bs4 import BeautifulSoup
import requests
from django.contrib import messages

# Create your views here.
def home_view(request):
    posts = Post.objects.all()
    return render(request,'a_posts/home.html',{'posts':posts})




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

                find_image = sourcecode.select('meta[property="og:image"]')
                image = find_image[0]['content']
                post.image = image

                find_title = sourcecode.select('meta[property="og:title"]')
                title = find_title[0]['content']
                post.title = title
                
                find_artist = sourcecode.select('meta[property="og:description"]')
                artist = find_artist[0]['content'].split('by')[1].strip() if 'by' in find_artist[0]['content'] else 'Unknown'
                post.artist = artist

                post.save()
                return redirect('home')
            
            except Exception as e:
                messages.error(request, f'Flickr error: {e}')
            
    return render(request, 'a_posts/post_create.html', {'form':form})


def post_delete_view(request,pk):
    post =Post.objects.get(id=pk)
    if request.method == 'POST':
        post.delete()
        messages.success(request, 'Post deleted successfully')

        return redirect('home')
    return render(request, 'a_posts/post_delete.html',{'post':post})

def post_edit_view(request,pk):
    post = Post.objects.get(id=pk)
    form = PostEditForm(instance=post)
    if request.method == 'POST':
        form = PostEditForm(request.POST, instance=post)
        if form.is_valid():
            form.save()
            messages.success(request, 'Post updated successfully')
            return redirect('home') 
    context ={
        'form': form,
        'post': post
    }
    return render(request, 'a_posts/post_edit.html', context)
