from django.shortcuts import render
from django import forms
from .models import Post, Comment

class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ['header', 'content', 'image', 'categories', 'status']



class CreateCommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ['text']

    