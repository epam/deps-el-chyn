import contextvars

from deps_el_chyn.extras.value_objects import UserValueObject

__all__ = ["user"]


user: contextvars.ContextVar[UserValueObject] = contextvars.ContextVar("user")
