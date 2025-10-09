from django.contrib.auth.backends import ModelBackend
from django.contrib.auth import get_user_model
from .models import Blacklist

class BlacklistBackend(ModelBackend):
    def authenticate(self, request, username=None, password=None, **kwargs):
        UserModel = get_user_model()
        try:
            user = UserModel._default_manager.get_by_natural_key(username)
            if user.check_password(password):
                # Kara listede mi kontrol et
                try:
                    blacklist = Blacklist.objects.get(user=user, is_active=True)
                    return None  # Kara listede ise giriş yapamaz
                except Blacklist.DoesNotExist:
                    return user  # Kara listede değilse giriş yapabilir
        except UserModel.DoesNotExist:
            return None 