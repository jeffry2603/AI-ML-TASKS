# AI-generated practice example
from functools import wraps


def check_pages(function):
    @wraps(function)
    def wrapper(pages):
        if pages < 1:
            return "Enter at least one page"
        return function(pages)

    return wrapper


@check_pages
def printing_cost(pages):
    return pages * 2


print(printing_cost(18))
print(printing_cost(0))
