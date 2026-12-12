"""Evaluate a cabinet type's parametric rows.

A cabinet built to one construction standard is arithmetic: a side panel is
`H`, a bottom is `W - 2*T`, a shelf is `W - 2*T - std.shelf_clearance`. So a
cabinet type is data - rows of expressions - rather than a Python class per
type, and the shop can add a type without a developer.

Two functions, deliberately module-level and taking no recordset of their
own, so they can be tested directly and so nothing in them can reach the
database on its own account.
"""

import math

from odoo import _
from odoo.exceptions import ValidationError
from odoo.tools import safe_eval

# Everything an expression may use. Nothing else is reachable: safe_eval
# refuses the dangerous opcodes, and a name that is not here is a NameError
# that `evaluate` turns into a sentence.
ALLOWED_BUILTINS = {
    'min': min,
    'max': max,
    'round': round,
    'int': int,
    'float': float,
    'abs': abs,
}


class Options:
    """The configured option values, reached as `opt.<code>`.

    A missing option raises `KeyError` carrying its own code, so the error a
    foreman reads names the option he forgot to declare rather than saying
    `opt` failed.
    """

    __slots__ = ('_values',)

    def __init__(self, values):
        self._values = dict(values or {})

    def __getattr__(self, name):
        try:
            return self._values[name]
        except KeyError:
            raise KeyError(name) from None

    def __contains__(self, name):
        return name in self._values


def build_namespace(standard, width, height, depth, options):
    """The only names a cabinet type's expressions can see.

    `standard` is the construction standard recordset, reachable as `std`;
    `T` is lifted out of it because board thickness appears in nearly every
    row and `std.board_thickness` would make them hard to read.
    """
    namespace = dict(ALLOWED_BUILTINS)
    namespace.update({
        'W': float(width),
        'H': float(height),
        'D': float(depth),
        'T': standard.board_thickness,
        'std': standard,
        'opt': Options(options),
    })
    return namespace


def evaluate(expression, namespace, label):
    """Evaluate one row's expression to a number, or say why it could not be.

    Everything that can go wrong here - a division by an option somebody set
    to zero, an option the type never declared, a typo - arrives as the
    expression raising, and leaves as a sentence naming the row, the
    expression and the reason. A traceback in front of a customer is the
    failure this function exists to prevent.
    """
    try:
        result = safe_eval.safe_eval(expression, namespace)
    except Exception as error:                              # noqa: BLE001
        raise ValidationError(_(
            "%(label)s: the expression %(expression)s could not be worked "
            "out.\n%(reason)s",
            label=label, expression=expression, reason=error,
        )) from error

    if isinstance(result, bool):
        # A condition row legitimately evaluates to True or False, and a
        # quantity row written as `1 if opt.has_back else 0` is a number.
        return float(result)
    if not isinstance(result, (int, float)):
        raise ValidationError(_(
            "%(label)s: the expression %(expression)s gave "
            "%(result)r, which is not a number. A panel's quantity, length "
            "and width are measurements.",
            label=label, expression=expression, result=result))
    if not math.isfinite(result):
        raise ValidationError(_(
            "%(label)s: the expression %(expression)s gave %(result)s, which "
            "is not a size anything can be cut to.",
            label=label, expression=expression, result=result))
    return float(result)
