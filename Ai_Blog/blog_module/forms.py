# blog_module/forms.py
from django import forms
from .models import Post, Comment

from django import forms
from django.utils.text import slugify

from .models import Post, Tag


class PostForm(forms.ModelForm):
    # Not a model field — lets users type new tags that don't exist yet.
    # Handled in save() below, which creates Tag objects and attaches them.
    custom_tags = forms.CharField(
        required=False,
        label='New Tags',
        help_text="Don't see the tag you want above? Add new ones here, comma separated.",
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'e.g. cooking, travel, react'
        })
    )

    class Meta:
        model = Post
        # excerpt intentionally excluded — filled in via Django admin for now,
        # AI will populate it automatically later.
        fields = ['title', 'content', 'tags']
        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter post title'
            }),
            'content': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 10,
                'placeholder': 'Write your post content here...'
            }),
            'tags': forms.CheckboxSelectMultiple(),
        }

    def save(self, commit=True):
        post = super().save(commit=commit)

        # commit=False would mean post.pk might not exist yet, which breaks
        # m2m .add() below. CreateView/UpdateView call save() with commit=True
        # by default, so this is safe as written for this project's usage.
        custom_tags_raw = self.cleaned_data.get('custom_tags', '')
        if custom_tags_raw:
            tag_names = [name.strip() for name in custom_tags_raw.split(',') if name.strip()]
            for name in tag_names:
                tag, _ = Tag.objects.get_or_create(
                    slug=slugify(name),
                    defaults={'name': name}
                )
                post.tags.add(tag)

        return post

class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ['content']
        widgets = {
            'content': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Write your comment...'
            })
        }
