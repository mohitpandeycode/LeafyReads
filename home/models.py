from django.db import models
from django.contrib.auth.models import User
from django.contrib.contenttypes.fields import GenericForeignKey
from django.contrib.contenttypes.models import ContentType
from django.core.validators import MinValueValidator, MaxValueValidator


class Feedback(models.Model):
    user = models.CharField(max_length=250)
    feedback_type = models.CharField(max_length=250,default="Other")
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"Feedback from {self.user} for {self.feedback_type}"


class Notification(models.Model):
    NOTIFICATION_TYPES = (
        ('promotion','promotion'),
        ('comment', 'Comment'),
        ('book_mention', 'Book Mention'),
        ('post_publish', 'Post Published'),
        ('like', 'Like'),
        ('draft_saved', 'Draft Saved'),
        ('book_review', 'Book Under Review'),
        ('book_published', 'Book Published'),
    )

    recipient = models.ForeignKey(User, on_delete=models.CASCADE, related_name='notifications')
    actor = models.ForeignKey(User, on_delete=models.CASCADE, related_name='caused_notifications', null=True, blank=True)
    
    # We store the formatted HTML message here
    message = models.TextField() 
    notification_type = models.CharField(max_length=20, choices=NOTIFICATION_TYPES)
    promotional_link = models.URLField(default='',blank=True,null=True)
    
    # Links to the actual object (Post, Book, etc.)
    content_type = models.ForeignKey(ContentType, on_delete=models.CASCADE)
    object_id = models.PositiveIntegerField()
    content_object = GenericForeignKey('content_type', 'object_id')

    is_read = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"Notification for {self.recipient}: {self.notification_type}"




class FarewellMessage(models.Model):

    name = models.CharField(
        max_length=100,
        verbose_name="Visitor Name"
    )

    rating = models.PositiveSmallIntegerField(
        validators=[
            MinValueValidator(1),
            MaxValueValidator(5)
        ],
        verbose_name="Experience Rating"
    )

    message = models.TextField(
        max_length=2000,
        verbose_name="Final Message"
    )

    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name="Submitted At"
    )

    class Meta:
        verbose_name = "Farewell Message"
        verbose_name_plural = "Farewell Messages"
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.name} - {self.rating}/5"