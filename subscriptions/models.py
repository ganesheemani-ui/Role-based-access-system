
# ##subscriptions app tells us details of user like(Subscription start date,Monthly/Yearly plan, Active/Expired status, Subscription history, Plan name, Expiry date, Subscription start date)

# from django.db import models
# ##From here copied from DRF documentation
# from django.contrib.auth import get_user_model
# #it is the recommended Django method to access the User model safely.
# from datetime import timedelta
# from django.utils.timezone import now

# User = get_user_model()

# class SubscriptionModel(models.Model):
#     user=models.ForeignKey(User,ondelete=models.CASCADE)
#     plan_name=models.CharField(max_length=150)
#     is_active=models.BooleanField(default=False)
#     start_date=models.DateTimeField()
#     expiry_date=models.DateTimeField()
#     created_at=models.DateTimeField(auto_now_add=True)
    
#     def save(self,*args,**kwargs):
#         if not self.expiry_date:
#             self.expiry_date = now() + timedelta(days=30)
        
#         super().save(*args, **kwargs)
#     def __str__(self):
#         return f"{self.user.email} - {self.plan_name}"
    