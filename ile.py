"""
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.colors import LogNorm
"""

indice_plage    = 2.
indice_foret    = 1.
indice_montagne = 10.
indice_riviere  = 1.e7
indice_mer      = 1.e10

def indice_ile(x):

    ### centre de l'ile en 0 de rayon 10
    if( (x[0]**2+x[1]**2) > 100.):
        val = indice_mer
    else:
        if( (x[0]**2+x[1]**2) > 81.):
            val = indice_plage
        elif( ((x[0]+2.)**2+(x[1]-1.)**2) > 25):
            val = indice_montagne
        else:
            val = indice_foret

        if(2.*x[0]-x[1] > 1. and 2.*x[0]-x[1] < 2.):
            if(x[0]+2.*x[1] > 1. and x[0]+2.*x[1] < 2.):
                val = indice_foret
            else:
                val = indice_riviere

    return val
