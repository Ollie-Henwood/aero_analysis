import numpy as np
import matplotlib.pyplot as plt
import finite_wing, infinite_wing, boundary_layer, xflr5
import graphing

class data_container(object):
    def __init__(self, name, specific:dict, constants:dict):
        self.name = name
        self.spec = specific
        self.cons = constants
        self.cons['rho_water'] = 1000 # density of water
        self.cons['g'] = 9.81

aero = data_container('infinite_wing', {}, {})

aero.cons['atmospheric_pressure'] = 100100 #Pa; default = 101325
Temperature_deg = 21.5 #Degrees C; default = 22
aero.cons['temperature_kelvin'] = Temperature_deg + 273 #K
aero.cons['rho'] = aero.cons['atmospheric_pressure']/287/aero.cons['temperature_kelvin']
aero.cons['x/c_values'] = np.array([0.0159,0.0714,0.175,0.317,0.510,0.698,0.0317,0.119,0.230,0.413,0.603,0.794]).astype(float)
aero.cons['chord'] = 0.063 # meters

aero = infinite_wing.aerofoil_geometry(aero)
aero = infinite_wing.lengths(aero)

#graphing.plot_aerofoil(aero)

wing = data_container('finite_wing', {}, {})
wing.cons['chord'] = 0.4
wing.cons['span'] = 1.11*2
wing.cons['area'] = wing.cons['chord'] * wing.cons['span']

xflr = data_container('xflr5', {}, {})
xflr = xflr5.readfile(xflr)

bound = data_container('boundary_layer', {}, {})
bound.cons['temperature_kelvin'] = 21.5 + 273
bound.cons['atmospheric_pressure'] = 100100
bound.cons['rho'] = bound.cons['atmospheric_pressure']/287/bound.cons['temperature_kelvin']
bound.cons['x_location'] = 0.265 # distance in m of the location of measurement from the leading edge.
bound.cons['nu'] = 1.5383e-5


graphing.plot_cl_alpha(aero, wing, xflr)