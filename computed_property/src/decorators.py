from functools import update_wrapper


class computed_property:

    def __init__(self, *args):
        self._args = args

    def __call__(self, func):
        self._func = func
        self._prop_name = self._func.__name__
        self._cache_id = f"_cache_{self._prop_name}"

        update_wrapper(self, func)
        return self

    def __get__(self, instance, owner):
        if not hasattr(instance, self._cache_id):
            setattr(instance, self._cache_id, {})

        cache = getattr(instance, self._cache_id)

        inst_attrs = vars(instance)
        props = list(set(inst_attrs).intersection(self._args))
        key = str({k: inst_attrs.get(k) for k in props})

        if key not in cache:
            cache[key] = self._func(instance)

        return cache[key]

    def setter(self, fset):
        self._fset = fset
        return self

    def __set__(self, instance, value):
        if self._fset is None:
            raise AttributeError(
                f"Error when setting the attribute {self._prop_name}"  # type: ignore
            )

        self._fset(instance, value)

    def deleter(self, fdel):
        self._fdel = fdel
        return self

    def __delete__(self, instance):
        if self._fdel is None:
            raise AttributeError(f"Error when deleting {self._prop_name}")  # type: ignore

        self._fdel(instance)
