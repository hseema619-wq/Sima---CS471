from django.urls import path
from . import views
urlpatterns = [
    path('index2/<int:val1>/', views.index2),
    path('<int:bookId>', views.viewbook),

    path('', views.index, name="books.index"),
    path('list_books/', views.list_books, name="books.list_books"),
    path('<int:bookId>/', views.viewbook, name="books.view_one_book"),
    path('aboutus/', views.aboutus, name="books.aboutus"),
    path("html5/links", views.links, name="links"),#lab5 task1
    path("html5/text/formatting", views.formatting, name="formatting"),#lab5 task2
    path('html5/listing', views.listing, name='listing'),#lab5 task3
    path('html5/tables', views.tables, name='tables'),#lab5 task4
    path('search', views.search, name='search'),#lab6 task1
    path('simple/query', views.simple_query, name='simple_query'),#lab7 task3
    path('complex/query', views.complex_query, name='complex_query'),#lab7 task4
    path('lab8/task1', views.task1),
    path('lab8/task2', views.task2),
    path('lab8/task3', views.task3),
    path('lab8/task4', views.task4),
    path('lab8/task5', views.task5),
    path('lab8/task7', views.task7, name='task7'),
    path('lab9/task1/', views.lab9_task1),
    path('lab9/task2/', views.lab9_task2),
    path('lab9/task3/', views.lab9_task3),
    path('lab9/task4/', views.lab9_task4),
    path('lab9/task5/', views.lab9_task5),
    path('lab9/task6/', views.lab9_task6),
    path('lab10_part1/listbooks', views.lab10_listbooks, name='lab10_listbooks'),
    path('lab10_part1/addbook/', views.lab10_addbook, name='lab10_addbook'),
    path('lab10_part1/editbook/<int:id>/', views.lab10_editbook, name='lab10_editbook'),
    path('lab10_part1/deletebook/<int:id>/', views.lab10_deletebook, name='lab10_deletebook'),
    path('lab10_part2/listbooks/', views.lab10_part2_listbooks, name='lab10_part2_listbooks'),
    path('lab10_part2/addbook/', views.lab10_part2_addbook, name='lab10_part2_addbook'),
    path('lab10_part2/editbook/<int:id>/', views.lab10_part2_editbook, name='lab10_part2_editbook'),
    path('lab10_part2/deletebook/<int:id>/', views.lab10_part2_deletebook, name='lab10_part2_deletebook'),
    # LAB 11 - TASK 1
    path('lab11/task1/students/', views.lab11_task1_list, name='lab11_task1_list'),
    path('lab11/task1/add/', views.lab11_task1_add, name='lab11_task1_add'),
    path('lab11/task1/edit/<int:id>/', views.lab11_task1_edit, name='lab11_task1_edit'),
    path('lab11/task1/delete/<int:id>/', views.lab11_task1_delete, name='lab11_task1_delete'),

    # LAB 11 - TASK 2
    path('lab11/task2/students/', views.lab11_task2_list, name='lab11_task2_list'),
    path('lab11/task2/add/', views.lab11_task2_add, name='lab11_task2_add'),
    path('lab11/task2/edit/<int:id>/', views.lab11_task2_edit, name='lab11_task2_edit'),
    path('lab11/task2/delete/<int:id>/', views.lab11_task2_delete, name='lab11_task2_delete'),

    # LAB 11 - TASK 3
    path('lab11/task3/images/', views.lab11_task3_list, name='lab11_task3_list'),
    path('lab11/task3/add/', views.lab11_task3_add, name='lab11_task3_add'),
    path('lab11/task3/edit/<int:id>/', views.lab11_task3_edit, name='lab11_task3_edit'),
    path('lab11/task3/delete/<int:id>/', views.lab11_task3_delete, name='lab11_task3_delete'),
]