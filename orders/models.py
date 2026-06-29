from django.db import models
from django.contrib.auth.models import AbstractBaseUser, BaseUserManager, User
# Create your models here.

# class AccountManager(BaseUserManager):
#     def create_user(self,username,email,first_name,last_name,password=None):
#         if not username:
#             raise ValueError("User must have an username")
#         if not email:
#             raise ValueError("user must have an email address")
        
#         user = self.model(
#             username=username,
#             first_name=first_name,
#             email = self.normalize_email(email),
#             last_name=last_name,
#         )
#         user.set_password(password)
#         user.save(using = self._db)
#         return user
#     def create_superuser(self,username,email,first_name,last_name,password):
#         user = self.create_user(
#             username=username,
#             first_name=first_name,
#             email = self.normalize_email(email),
#             last_name=last_name,
#             password=password
#         )
#         user.is_admin = True
#         user.is_superadmin = True
#         user.is_staff = True
#         user.is_active = True
#         user.save(using = self._db)
#         return user


# class Account(AbstractBaseUser):
#     username = models.CharField(max_length=120,unique=True)
#     email =  models.EmailField(max_length=120,unique=True)
#     first_name = models.CharField(max_length=120,unique=True)
#     last_name = models.CharField(max_length=120,unique=True)
#     date_joined = models.DateTimeField(auto_now_add=True)
#     last_login= models.DateTimeField(auto_now=True)

#     is_admin = models.BooleanField(default=False)
#     is_staff = models.BooleanField(default=False)
#     is_active = models.BooleanField(default=False)
#     is_superadmin = models.BooleanField(default=False)

#     USERNAME_FIELD = 'email'
#     REQUIRED_FIELDS = ['first_name','last_name','username']

#     objects = AccountManager()

#     def has_perm(self,perm, obj=None ):
#         return True
        

#     def has_module_perms(self,app_label):
#         return self.is_admin



class Product(models.Model):
    name = models.CharField(max_length=200)
    description = models.TextField(blank = True)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    category = models.CharField(max_length=100)
    in_stock = models.BooleanField(default = True)

    def __str__(self):
        return self.name

class Order(models.Model):
    STATUS_CHOICES = [
        ("pending", "Pending"),
        ("dispatched", "Dispatched"),
        ("delivered", "Delivered"),
        ("cancelled", "Cancelled"),
    ]
    user = models.ForeignKey(User,on_delete=models.CASCADE, related_name="orders")
    product = models.ForeignKey(Product,on_delete=models.SET_NULL,null=True, related_name="orders")
    product_name = models.CharField(max_length=255)
    amount = models.DecimalField(max_digits=10, decimal_places=2, null = True)
    status = models.CharField(max_length=80,choices=STATUS_CHOICES, default="pending")
    carrier = models.CharField(max_length=150, blank=True)
    tracking_number = models.CharField(max_length=150,blank=True)
    delivery = models.TextField(blank=True)
    created_at = models.DateTimeField()
    updated_at = models.DateTimeField(auto_now=True,null=True)

    def __str__(self):
        return f'Order #{self.id} - {self.product_name} - ({self.status})'


class RefundRequest(models.Model):
    STATUS_CHOICES = [
        ("pending", "Pending"),
        ("approved", "Approved"),
        ("denied", "Denied"),
    ]
    order = models.ForeignKey(Order,on_delete=models.CASCADE, related_name='refund_requests')
    user = models.ForeignKey(User,on_delete=models.CASCADE, related_name='refund_requests')
    reason = models.TextField()
    status = models.CharField(max_length=55, choices=STATUS_CHOICES, default="pending")
    created_at = models.DateTimeField()
    updated_at = models.DateTimeField(auto_now=True,null=True)
    def __str__(self):
        return f'Refund for Order #{self.order.id} - {self.status}'

