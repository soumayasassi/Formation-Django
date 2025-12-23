from  django.contrib import   admin
from .models import Task, Person
from django.contrib.auth.models import User

# Register your models here.
@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    fieldsets = (
    (None, {'fields': ('title','description','assigned_to')}),
    ('Status information', {'fields': ('status','due_date'), 'classes': ('collapse',)}),
    )
    list_display = ('title', 'assigned_to','due_date','status')
    @admin.display(boolean=True,description='Overdue?')
    def is_overdue(self,obj):
        from django.utils import timezone

        if obj.due_date :
            return obj.due_date < timezone.now().date() and obj.status != 'DONE'
        return False
    list_filter = ('status','due_date')
    search_fields = ('title','description')
    ordering = ('-due_date',)

class PersonAdmin(admin.ModelAdmin):
    list_display = ('username', 'email','first_name', 'last_name','task_count')
    @admin.display(description='Task count')
    def task_count(self, obj):
        return not obj.tasks.count()
    search_fields = ('username', 'email')
admin.site.register(Person, PersonAdmin)
