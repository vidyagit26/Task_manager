from django.db import models

# Create your models here.
class Project(models.Model):
    title = models.CharField(max_length=50)
    created_at = models.DateField(auto_now_add=True)

    def __str__(self):
        return self.title

class Task(models.Model):

    status = [
        ("Todo","Todo"),
        ("in progress","in progress"),
        ("completed","completed")
    ]  

    priority = [
        ("low","low"),
        ("medium","medium"),
        ("high","high")
    ] 

    task_title = models.CharField(max_length=100) 
    task_description = models.TextField(blank=True)
    status = models.CharField(max_length=100,choices=status,default="Todo")
    priority = models.CharField(max_length=100,choices=priority,default="medium")
    due_date = models.DateField()
    created_at = models.DateField(auto_now_add=True)
    updated_at = models.DateField(auto_now=True)  # refresh the date in each save method
    project = models.ForeignKey(Project,on_delete=models.CASCADE)

    def __str__(self):
        return self.task_title
