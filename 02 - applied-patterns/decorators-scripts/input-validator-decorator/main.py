import functools
import inspect


def validate_types(func):

    @functools.wraps(func)
    def wrapper(*args, **kwargs):

        sig: inspect.Signature = inspect.signature(func)
        bound_args: inspect.BoundArguments = sig.bind(*args, **kwargs)

        for name, value in bound_args.arguments.items():
            expected_type = func.__annotations__.get(name)

            if expected_type is not None and not isinstance(value, expected_type):
                raise TypeError(
                        f"parameter - {name} | expected type - {expected_type} | what was received - {type(value)}"
                    )

        return func(*args, **kwargs)
