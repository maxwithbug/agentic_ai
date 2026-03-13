from functools import wraps

def log_activity(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        print(f"Logging activity for function: {func.__name__}")
        result = func(*args, **kwargs)
        print(f"Finished activity for function: {func.__name__}")
        return result
    return wrapper

@log_activity
def sample_function(x, y):
    return x + y

result = sample_function(5, 10)
print(f"Result of sample_function: {result}")