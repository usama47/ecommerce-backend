from jinja2 import Environment
from django.contrib.staticfiles.storage import staticfiles_storage
from django.urls import reverse


def url_for(view_name, *args, **kwargs):
    """
    Helper exposed to Jinja as `url` so templates can do:
      {{ url('dashboard:product-edit', product.id) }}
    The extra positional arguments are passed as `args` to Django's `reverse`.
    """
    return reverse(view_name, args=args, kwargs=kwargs)


def environment(**options):
    env = Environment(**options)
    env.globals.update(
        {
            "static": staticfiles_storage.url,
            "url": url_for,
        }
    )
    return env

