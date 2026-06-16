from rest_framework.permissions import IsAuthenticated,BasePermission

##Permissions
##ermissions control access to APIs.    ex:Only premium users can access premium courses.
class OnlySubscribeduser(BasePermission):
    def has_permission(self,request,view):
        return request.user.issubscibeduser