"""Recurring cast of Yama, built from artlib man()/woman()/child(). Everyone is drawn clothed and plain; no explicit imagery."""
import artlib
from artlib import *

def platonov(x, y, s=1.0, flip=1, **k):   # the reporter: thin, dark hair, small dark moustache, a worn grey-green coat
    return man(x, y, s, flip, **{**dict(coat="#44483c", trousers="#2a2a2c", hair="#2c2018", style="short", moust="#2c2018"), **k})
def lichonin(x, y, s=1.0, flip=1, **k):   # the student: tall, fair hair, a dark student's tunic
    return man(x, y, s, flip, **{**dict(coat="#23283a", trousers="#1e2230", hair="#c4944c", style="short", tall=1.06), **k})
def yarchenko(x, y, s=1.0, flip=1, **k):  # the student friend: slim, dark hair, a neat grey coat
    return man(x, y, s, flip, **{**dict(coat="#4a4c5a", trousers="#23232c", hair="#1c1418", style="short"), **k})
def soloviev(x, y, s=1.0, flip=1, **k):   # the stout student with a beard
    return man(x, y, s, flip, **{**dict(coat="#5a4a3a", trousers="#2a2220", hair="#4a2e1c", style="short", beard=("#4a2e1c", 40), wide=1.15), **k})
def zhenka(x, y, s=1.0, flip=1, **k):     # Jennka: dark hair in a bun, a dark red dress
    return woman(x, y, s, flip, **{**dict(dress="#7a2a30", hair="#241618", style="bun"), **k})
def tamara(x, y, s=1.0, flip=1, **k):     # Tamara: quiet, black hair, a deep green dress
    return woman(x, y, s, flip, **{**dict(dress="#2f5a50", hair="#16100e", style="bun"), **k})
def lyuba(x, y, s=1.0, flip=1, **k):      # Lyubka: young, fair hair, a pale-blue dress
    return woman(x, y, s, flip, **{**dict(dress="#7a94b4", hair="#d9b868", style="long"), **k})
def anna_markovna(x, y, s=1.0, flip=1, **k):  # the madam: stout, grey-brown hair, a heavy dark-violet dress
    return woman(x, y, s, flip, **{**dict(dress="#4a2e4e", hair="#6a5a50", style="bun", wide=1.3), **k})
def simeon(x, y, s=1.0, flip=1, **k):     # the doorman: huge, bald, a dark livery coat
    return man(x, y, s, flip, **{**dict(coat="#2a2a30", trousers="#1c1c22", hair="#1c1418", style="bald", wide=1.3, tall=1.1), **k})
def girl(x, y, s=1.0, flip=1, **k):       # any other woman of the house
    return woman(x, y, s, flip, **{**dict(dress="#a8584a", hair="#5a3a24", style="bun"), **k})
