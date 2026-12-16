"""KOI COFFEE • a corner open all night."""
from .shapes import Shop
from .people import server, patrons, pedestrian
from .building import shell, windows, marque
from .props import tables, lamps
from .service import counter, espresso, vitrine, back_bar


def build(k):
    s = Shop(k)
    for part in (shell, windows, marque, tables, lamps, counter, espresso, vitrine, back_bar,
                 server, patrons, pedestrian):
        part(s)
    s.flush()
