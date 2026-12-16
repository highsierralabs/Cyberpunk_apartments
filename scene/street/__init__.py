"""Night market, canalside ward 08."""
from .lantern import lantern, soda
from .paving import paving
from .ward import district
from .services import utilities, rainfall


def build(k):
    lantern(k)
    soda(k)
    paving(k)
    district(k)
    utilities(k)
    rainfall(k)
