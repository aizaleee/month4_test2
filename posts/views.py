from django.shortcuts import render, get_object_or_404, redirect
from django.views.generic import CreateView, DetailView, ListView, UpdateView, DeleteView, TemplateView
from posts.models import Category, Comment, Post
from django.forms.models import BaseModelForm
from django.http import Http404, HttpRequest, HttpResponse
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.db.models import Q


from django.urls import reverse_lazy

from posts.forms import  PostForm, CreateCommentForm
class AboutView(TemplateView):
    template_name = "base.html"


class PostsListView(ListView):
    model = Post
    template_name = "posts/post_view.html"
    context_object_name = "posts"
    paginate_by = 6

    def get_queryset(self):
        queryset = Post.objects.filter(status='published')
        query = self.request.GET.get('q')
        category = self.request.GET.get('category')
        
        if query:
            queryset = queryset.filter(
                Q(header__icontains=query) | Q(content__icontains=query)
            )
        if category:
            queryset = queryset.filter(categories__id=category)
        
        self.request.session['post_filters'] = {
            'q': query,
            'category': category,
        }
        return queryset.distinct() 
    
    # def get_context_data(self, **kwargs):
    #     context = super().get_context_data(**kwargs)
    #     context['query'] = self.request.GET.get('q', '')
    #     context['categories'] = Category.objects.all()
    #     return context
    

class PostDetailView(DetailView):
    model = Post
    template_name = 'posts/post_detail.html'
    context_object_name = "post"
    # success_url = reverse_lazy('post_list')

    def get(self, request: HttpRequest, *args, **kwargs) -> HttpResponse:
        self.object = self.get_object()
        if self.object.status != 'published' and self.request.user != self.object.author:
            raise Http404("post was not found ")
        return super().get(request, *args, **kwargs)

    #
    

class PostCreateView(LoginRequiredMixin, CreateView):
    model = Post
    template_name = "posts/create_post.html"
    form_class = PostForm
    success_url = reverse_lazy("post_list")
    def form_valid(self, form: BaseModelForm) -> HttpResponse:
        form.instance.author = self.request.user
        return super().form_valid(form)


class PostUpdateView(LoginRequiredMixin,UserPassesTestMixin,  UpdateView):
    model = Post
    form_class = PostForm
    template_name =  "posts/edit_post.html"
    success_url = reverse_lazy("post_list")

    def test_func(self):
        return self.get_object().author == self.request.user


    # def get_queryset(self) :
    #     return super().get_queryset().filter(user=self.request.user)
    


class PostDeleteView(LoginRequiredMixin,UserPassesTestMixin, DeleteView):
    model = Post
    template_name =  "posts/delete_post.html"
    success_url = reverse_lazy('post_list')

    def test_func(self):
        return self.get_object().author == self.request.user



class CommentCreateView(LoginRequiredMixin, CreateView):
    model = Comment
    form_class = CreateCommentForm

    def form_valid(self, form):
        post = get_object_or_404(Post, pk=self.kwargs['pk'])
        form.instance.user = self.request.user
        form.instance.post = post
        return super().form_valid(form)

    def get_success_url(self):
        return reverse_lazy('post_detail', kwargs={'pk': self.kwargs['pk']})