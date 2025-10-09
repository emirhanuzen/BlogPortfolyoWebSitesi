from django.contrib import admin
from .models import Post, Comment, Category

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug', 'created_at', 'updated_at')
    search_fields = ('name',)
    prepopulated_fields = {'slug': ('name',)}

@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'category', 'created_at', 'status')
    list_filter = ('status', 'category', 'created_at')
    search_fields = ('title', 'content')
    prepopulated_fields = {'slug': ('title',)}
    raw_id_fields = ('author',)
    date_hierarchy = 'created_at'
    ordering = ('-created_at',)
    readonly_fields = ('created_at', 'updated_at')
    list_editable = ('status',)
    actions = ['make_published', 'make_draft']

    def make_published(self, request, queryset):
        queryset.update(status='published')
    make_published.short_description = "Seçili yazıları yayınla"

    def make_draft(self, request, queryset):
        queryset.update(status='draft')
    make_draft.short_description = "Seçili yazıları taslak yap"

    fieldsets = (
        (None, {
            'fields': ('title', 'slug', 'content', 'image', 'author', 'category', 'status')
        }),
        ('Tarihler', {
            'fields': ('created_at', 'updated_at')
        }),
    )

@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ('post', 'author', 'content_preview', 'created_at', 'is_approved')
    list_filter = ('is_approved', 'created_at')
    search_fields = ('content', 'author__username', 'post__title')
    raw_id_fields = ('post', 'author')
    readonly_fields = ('created_at', 'updated_at')
    list_per_page = 20
    list_editable = ('is_approved',)
    fieldsets = (
        (None, {
            'fields': ('post', 'author', 'content', 'is_approved')
        }),
        ('Tarihler', {
            'fields': ('created_at', 'updated_at')
        }),
    )

    def content_preview(self, obj):
        return obj.content[:100] + '...' if len(obj.content) > 100 else obj.content
    content_preview.short_description = 'Yorum'