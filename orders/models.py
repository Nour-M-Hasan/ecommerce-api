from django.db import models
# from django.conf import settings

# class Cart(models.Model):
#     user = models.OneToOneField(
#         settings.AUTH_USER_MODEL,
#         on_delete=models.CASCADE
#     )
#     created_at = models.DateTimeField(auto_now_add=True)

#     def __str__(self):
#         return f"Cart({self.user.username})"


# class Order(models.Model):
#     class Status(models.TextChoices):
#         PENDING = "pending", "Pending"
#         PAID = "paid", "Paid"

#     user = models.ForeignKey(
#         settings.AUTH_USER_MODEL,
#         on_delete=models.CASCADE
#     )
#     status = models.CharField(
#         max_length= 20,
#         choices=Status.choices,
#         default=Status.PENDING
#     )
#     total = models.DecimalField(max_digits=10, decimal_places=2, default=0)
#     created_at = models.DateTimeField(auto_now_add=True)