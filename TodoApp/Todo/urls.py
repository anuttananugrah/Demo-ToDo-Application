from django.urls import path
from Todo.views import *

urlpatterns=[
    path('userhome',UserHomeView.as_view(),name='userhome'),
    path('addtodo',AddTodoView.as_view(),name='addtodo'),
    path('viewtodo',ViewTodoView.as_view(),name='viewtodo'),
    path('completeksts/<int:eid>/<str:status>',CompleteTodoView.as_view(),name='cmpltsts'),
    # path('cancellsts/<int:eid>',CancelldTodoView.as_view(),name='canlsts'),
    path('dlttodo/<int:tid>',DeleteTodoView.as_view(),name='dlttodo'),
    path('edittodo/<int:tid>',EditTodoView.as_view(),name='edittodo')
]