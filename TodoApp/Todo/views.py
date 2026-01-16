from django.shortcuts import render,redirect
from django.views import View
from Todo.form import TodoModelForm
from Todo.models import TodoModel
from django.contrib import messages


# Create your views here.

class UserHomeView(View):
    def get (self,request):
        return render(request,'userhome.html')
    

class AddTodoView(View):
    def get (self,request):
        form=TodoModelForm
        return render(request,'addtodo.html',{'form':form})
    def post(self,request):
        form_data=TodoModelForm(data=request.POST)
        userobj=request.user
        if form_data.is_valid():
            todo=form_data.save(commit=False)
            todo.user=userobj
            todo.save()
            messages.info(request,'SuccessFully Added')
            return redirect('userhome')
        messages.error(request,"Enter Valid Inputs")
        return render(request,'addtodo.html',{'form':form_data})



class ViewTodoView(View):
    def get(self,request):
        tododata=TodoModel.objects.filter(user=request.user)
        return render(request,'viewtodo.html',{'data':tododata})
    
class CompleteTodoView(View):
    def get(self,request,**kwargs):
        e2id=kwargs.get('eid')
        todo=TodoModel.objects.get(id=e2id)
        status=kwargs.get('status')
        todo.status=status
        todo.save()
        return redirect('viewtodo')
    
    
# class CancelldTodoView(View):
#     def get(self,request,**kwargs):
#         e2id=kwargs.get('eid')
#         ewk=TodoModel.objects.get(id=e2id)
#         ewk.status="Cancelled"
#         ewk.save()
#         return redirect('viewtodo')

class DeleteTodoView(View):
    def get(self,request,**kwargs):
        tdid=kwargs.get('tid')
        TodoModel.objects.get(id=tdid).delete()
        qo=TodoModel.objects.get(id=tdid)
        messages.success(request,'Todo removed succesfully')
        # qo.delete()
        return redirect('viewtodo')
    
class EditTodoView(View):
    def get(self,request,**kwargs):
        tid=kwargs.get('tid')
        todo=TodoModel.objects.get(id=tid)
        form=TodoModelForm(instance=todo)
        return render(request,'edittodo.html',{'form':form})
    def post(self,request,**kwargs):
        tid=(kwargs.get('tid'))
        todo=TodoModel.objects.get(id=tid)
        form_data=TodoModelForm(data=request.POST,instance=todo)
        if form_data.is_valid():
            todo.save()
            messages.success(request,'todo succesfully updated')
            return redirect('viewtodo')
        return render(request,'edittodo.html',{'form':form_data})


        # if form_data.is_valid():
        #     ewk=TodoModel.objects.get(id=e2id)
        #     ewk.title=form_data.cleaned_data.get('title')
        #     ewk.description=form_data.cleaned_data.get('desc')
        #     ewk.final_date=form_data.cleaned_data.get('ldate')
        #     ewk.save()
        #     return redirect("viewwork")
        # return render(request,'workview.html',{'form':form_data})

    