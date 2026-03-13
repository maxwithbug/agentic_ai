from functools import wraps

def require_admin(func):
    @wraps(func)
    def wrapper(user, *args, **kwargs):
        if user != 'admin':
            print("Access denied. Admins only.")
            return None
        else:
             return func(user, *args, **kwargs)
    return wrapper


@require_admin
def access_sensitive_data(user):
    print("Accessing sensitive data...")


access_sensitive_data('user')
access_sensitive_data('admin')  # Should allow access
