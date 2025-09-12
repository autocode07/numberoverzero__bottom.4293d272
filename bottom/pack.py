""" Simplified support for rfc2812 """
# https://tools.ietf.org/html/rfc2812
import collections.abc
MISSING = object()


def b(field, kwargs, present=MISSING, missing=''):
    '''
    Return `present` value (default to `field`) if `field` in `kwargs` and
    Truthy, otherwise return `missing` value
    '''
    if bool(kwargs.get(field, False)):
        return field if present is MISSING else str(present)
    return str(missing)


def f(field, kwargs, default=MISSING):
    ''' Alias for more readable command construction '''
    if default is not MISSING:
        return str(kwargs.get(field, default))
    return str(kwargs[field])


def pack(field, kwargs, default=MISSING, sep=","):
    ''' Util for joining multiple fields with commas '''
    if default is not MISSING:
        value = kwargs.get(field, default)
    else:
        value = kwargs[field]
    if isinstance(value, str):
        return value
    elif isinstance(value, collections.abc.Iterable):
        return sep.join(str(f) for f in value)
    else:
        return str(value)


def pack_command(command, **kwargs):
    """ Pack a command to send to an IRC server """
    if command == "ISON":
        return "ISON " + pack("nick", kwargs, sep=" ")
    else:
        raise ValueError("Unknown command '{}'".format(command))
