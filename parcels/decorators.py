from django.contrib.auth.decorators import user_passes_test


def worker_required(view_func):
    decorated = user_passes_test(
        lambda u: u.is_authenticated and hasattr(u, 'profile') and u.profile.role == 'worker'
    )(view_func)
    return decorated
