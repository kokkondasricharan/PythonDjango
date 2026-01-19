from django.shortcuts import render
from django.views.generic import View, TemplateView, ListView, DetailView, CreateView, UpdateView, DeleteView
from django.http import HttpResponse
from basic_app.models import School, Student
from django.urls import reverse_lazy

# Create your views here.

# class CBView(View):
#     def get(self, request):
#         return HttpResponse("Class Based Views are Cool!!!!!")




# def index(request):
#     return render(request, 'index.html')

class IndexView(TemplateView):
    template_name = 'index.html'


#     def get_context_data(self, **kwargs):     
#         context = super().get_context_data(**kwargs)
#         context['injectme'] = 'Basic Injection'
#         return context

class SchoolListView(ListView):
    model = School
    context_object_name = 'school_list'
    # return school_list as it is inheriting listview (lowercase model name + _list)

class SchoolDetailView(DetailView):
    model = School
    context_object_name = 'school_detail'
    template_name = 'basic_app/school_detail.html'
    # return school_detail as specified in context_object_name

class SchoolCreateView(CreateView):
    model = School
    fields = ('name', 'principal', 'Location')
    # default template_name = school_form.html
    # default success_url = school_detail.html of created object


class SchoolUpdateView(UpdateView):
    model = School
    fields = ('name', 'principal')
    # default template_name = school_form.html
    # default success_url = school_detail.html of updated object


class SchoolDeleteView(DeleteView):
    model = School
    success_url = reverse_lazy("basic_app:list")