from django.db import models

# Create your models here.
from django.contrib.auth.models import User

class Category(models.Model):
    name = models.CharField(max_length=100, verbose_name="Tên danh mục")
    def __str__(self):
        return self.name

class Post(models.Model):
    title = models.CharField(max_length=255, verbose_name="Tiêu đề")
    image = models.ImageField(upload_to='post_images/', null=True, blank=True, verbose_name="Ảnh bìa")
    content = models.TextField(verbose_name="Nội dung")

    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, related_name='posts', blank=True)

    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Ngày tạo")
    updated_at = models.DateTimeField(auto_now=True, verbose_name= "Ngày cập nhật")

    author = models.ForeignKey(User, on_delete=models.CASCADE, related_name='posts')

    def __str__(self):
        return self.title
    
class Comment(models.Model):
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name='comments', verbose_name="Bài viết")
    author = models.ForeignKey(User, on_delete=models.CASCADE, related_name='comments', verbose_name="Tác giả")
    content = models.TextField(verbose_name="Nội dung bình luận")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Ngày tạo")

    def __str__(self):
        return f'Comment by {self.author.username} on {self.post.title}'