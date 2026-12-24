# pypurs: raw
import math


def _i32(x):
    return ((x + 0x80000000) & 0xFFFFFFFF) - 0x80000000


def abs(x):
    return math.fabs(x)


def acos(x):
    return math.nan if (math.isnan(x) or x < -1.0 or x > 1.0) else math.acos(x)


def asin(x):
    return math.nan if (math.isnan(x) or x < -1.0 or x > 1.0) else math.asin(x)


def atan(x):
    return math.nan if math.isnan(x) else math.atan(x)


def atan2(y):
    return lambda x: math.nan if (math.isnan(y) or math.isnan(x)) else math.atan2(y, x)


def ceil(x):
    return x if (math.isnan(x) or math.isinf(x) or x == 0.0) else float(math.ceil(x))


def cos(x):
    return math.nan if (math.isnan(x) or math.isinf(x)) else math.cos(x)


def exp(x):
    if math.isnan(x):
        return math.nan
    try:
        return math.exp(x)
    except OverflowError:
        return math.inf


def floor(x):
    return x if (math.isnan(x) or math.isinf(x) or x == 0.0) else float(math.floor(x))


def imul(a):
    return lambda b: _i32(a * b)


def trunc(x):
    return x if (math.isnan(x) or math.isinf(x) or x == 0.0) else float(math.trunc(x))


def log(x):
    if math.isnan(x) or x < 0.0:
        return math.nan
    if x == 0.0:
        return -math.inf
    return math.log(x)


def max(n1):
    def _g(n2):
        if math.isnan(n1) or math.isnan(n2):
            return math.nan
        return n1 if n1 >= n2 else n2

    return _g


def min(n1):
    def _g(n2):
        if math.isnan(n1) or math.isnan(n2):
            return math.nan
        return n1 if n1 <= n2 else n2

    return _g


def pow(n):
    def _g(p):
        if math.isnan(p):
            return math.nan
        if p == 0.0:
            return 1.0
        if math.isnan(n):
            return math.nan
        try:
            return math.pow(n, p)
        except ValueError:
            return math.nan
        except OverflowError:
            return math.inf

    return _g


def remainder(n):
    def _g(m):
        if m == 0.0 or math.isnan(n) or math.isnan(m) or math.isinf(n):
            return math.nan
        return math.fmod(n, m)

    return _g


def round(x):
    if math.isnan(x) or math.isinf(x) or x == 0.0:
        return x
    if -0.5 <= x < 0.0:
        return -0.0
    return float(math.floor(x + 0.5))


def sin(x):
    return math.nan if (math.isnan(x) or math.isinf(x)) else math.sin(x)


def sqrt(x):
    return math.nan if (math.isnan(x) or x < 0.0) else math.sqrt(x)


def tan(x):
    return math.nan if (math.isnan(x) or math.isinf(x)) else math.tan(x)


e = math.e
ln2 = math.log(2.0)
ln10 = math.log(10.0)
log2e = 1.0 / ln2
log10e = 1.0 / ln10
pi = math.pi
tau = 2.0 * math.pi
sqrt1_2 = math.sqrt(0.5)
sqrt2 = math.sqrt(2.0)
