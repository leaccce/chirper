from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser
from feed.models import Post
from .forms import CustomUserCreationForm, CustomUserChangeForm

class PostInline(admin.TabularInline):
    model = Post
    extra = 0  # Set to 1 if you want a blank row to add a new post manually
    fields = ('content', 'created_at') # Which columns to show
    readonly_fields = ('created_at',) # Make timestamp read-only
    can_delete = True # Allow admin to delete posts here

class CustomUserAdmin(UserAdmin):
    # 2. Add the inline to the User Admin configuration
    inlines = [PostInline]

    # 3. Update the list display to show a count of posts
    list_display = ['username', 'email', 'is_staff', 'post_count']

    # This function calculates the count for the list view
    def post_count(self, obj):
        # 'posts' comes from the related_name='posts' you set in feed/models.py
        return obj.posts.count()
    
    post_count.short_description = 'Total Posts'

    # Keep your existing fieldsets for Bio/Profile Pic
    fieldsets = UserAdmin.fieldsets + (
        ('Profile Info', {'fields': ('bio', 'profile_picture')}),
    )

admin.site.register(CustomUser, CustomUserAdmin)