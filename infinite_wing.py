import csv
import numpy as np
from numpy.polynomial.polynomial import Polynomial as poly
import matplotlib.pyplot as plt
import pandas as pd
import graphing

# Get data from file:
def readfile(aero:object, filenum:int):
    '''Reads and calculates aerofoil data from pressure tappings .csv files.

    Parameters
    ----------
    aero : object
           Object to contain aerofoil data and constants
    filenum: int
             Integer describing which file should be read.
    
    Returns
    -------
    object
        Object containing aerofoil data and constants
    '''

    filename = 'data_files/aerofoil_lab/' + str(filenum).zfill(2) + "_aerofoil.csv"
    data = csv.reader(open(filename, 'r'), delimiter=",")
    column1, column2 = [], []

    for row in data:
        column1.append(row[0])
        column2.append(row[1])

    names = column1[1:len(column1)]
    values = column2[1:len(column2)]

    aero.spec['alpha_deg'] = float(values[0])
    aero.spec['alpha_rad'] = aero.spec['alpha_deg']*np.pi/180
    aero.spec['manometer_angle_rad'] = float(values[1])*np.pi/180
    aero.spec['total_pressure_height'] = float(values[2])/1000  # in meters H2O
    aero.spec['static_pressure_height'] = float(values[3])/1000 # in meters H2O

    aero.spec['tappings_height'] = np.array(values[4:len(values)]).astype(float)/1000

# Define a function to calculate the Velocity  
    delta_h = aero.spec['total_pressure_height']-aero.spec['static_pressure_height']
    aero.spec['u_inf'] = np.sqrt(delta_h/(0.5 * (aero.cons['rho']/aero.cons['rho_water']) * (1/(aero.cons['g']*np.cos(aero.spec['manometer_angle_rad'])))))

# Define a function to calculate the Cp
    tappings_cp = []
    for tap_height in enumerate(aero.spec['tappings_height']):
        tappings_cp.append((aero.cons['rho_water']*aero.cons['g']*(tap_height[1] - aero.spec['static_pressure_height'])) / (0.5 * aero.cons['rho'] * aero.spec['u_inf']**2))
    
    aero.spec['tappings_cp'] = np.array(tappings_cp).astype(float)

# Define a function to process the array

    #graphing.plot_cp_dist(aero)

# Define a function function to find Cl by integrating the pressure coefficient
    cl,cd = 0,0
    for i in enumerate(aero.spec['tappings_cp']):
        if i[0] > 5: # we are looking at upper surface
            cl = cl - i[1]*aero.cons['tappings_int_lengths'][i[0]]*np.cos(aero.spec['alpha_rad']-np.arctan(aero.cons['slope'][int(aero.cons['x/c_values'][i[0]]*10000)]))
        else: # lower surface
            cl = cl + i[1]*aero.cons['tappings_int_lengths'][i[0]]*np.cos(aero.spec['alpha_rad']-np.arctan(aero.cons['slope'][int(aero.cons['x/c_values'][i[0]]*10000)]))

        if i[0] > 5: # we are looking at upper surface
            cd = cd - i[1]*aero.cons['tappings_int_lengths'][i[0]]*np.sin(aero.spec['alpha_rad']-np.arctan(-1*aero.cons['slope'][int(aero.cons['x/c_values'][i[0]]*10000)]))
        else: # lower surface
            cd = cd + i[1]*aero.cons['tappings_int_lengths'][i[0]]*np.sin(aero.spec['alpha_rad']-np.arctan(-1*aero.cons['slope'][int(aero.cons['x/c_values'][i[0]]*10000)]))
        
    aero.spec['cl'] = cl/aero.cons['chord']
        
    cn = (np.trapezoid(aero.spec['tappings_cp'][0:6]*aero.cons['tappings_int_lengths'][0:6], aero.cons['x/c_values'][0:6])-np.trapezoid(aero.spec['tappings_cp'][6:]*aero.cons['tappings_int_lengths'][6:], aero.cons['x/c_values'][6:]))/aero.cons['chord']

    ct = (np.trapezoid(aero.spec['tappings_cp'][6:]*aero.cons['tappings_int_lengths'][6:]*aero.cons['discrete_slope'][6:], aero.cons['x/c_values'][6:])-np.trapezoid(aero.spec['tappings_cp'][0:6]*aero.cons['tappings_int_lengths'][0:6]*aero.cons['discrete_slope'][0:6], aero.cons['x/c_values'][0:6]))/aero.cons['chord']
    
    #aero.spec['cl'] = cn*np.cos(aero.spec['alpha_rad']) - ct*np.sin(aero.spec['alpha_rad'])
    aero.spec['cd'] = -cn*np.sin(-aero.spec['alpha_rad']) + ct*np.cos(-aero.spec['alpha_rad'])
    return aero

# Define a function to find the slope of the aerofoil
def aerofoil_geometry(aero:object):
    '''Generates a NACA 0020 geometry.

    Parameters
    ----------
    constants: object
               Object to contain constants.
    
    Returns
    -------
    object
        Constants object now containing geometry data under keys: 'x', 'y', 's' (curved displacement variable), 'slope'.
    '''
    def naca0020(x):
        '''This function takes the x coordinate and returns the positive y coordinate of the aerofoil'''
        t=0.20
        y = (5*t)*((0.2969*x**0.5)-(0.1260*x)-(0.3516*x**2)+(0.2843*x**3)-(0.1015*x**4))
        return(y)
    
    x_over_c = np.linspace(0,1,10000)
    y_over_c = naca0020(x_over_c)
    aero.cons['slope'] = np.gradient(y_over_c,1/10000) #0-10000
    aero.cons['slope_lower'] = np.gradient(-y_over_c,1/10000)
    
    aero.cons['x'] = x_over_c*aero.cons['chord'] # 0-c
    aero.cons['y'] = y_over_c*aero.cons['chord']
    aero.cons['y_lower'] = -1*y_over_c*aero.cons['chord']

    discrete_slope = []
    discrete_tangent = []
    for i in enumerate(aero.cons['x/c_values']):
        if i[0] < 6: # lower surface
            discrete_slope.append(aero.cons['slope_lower'][int(i[1]*10000)])
            discrete_tangent.append(-1/aero.cons['slope_lower'][int(i[1]*10000)])
        else: # upper surface
            discrete_slope.append(aero.cons['slope'][int(i[1]*10000)])
            discrete_tangent.append(-1/aero.cons['slope'][int(i[1]*10000)])
    aero.cons['discrete_slope'] = np.array(discrete_slope)
    aero.cons['discrete_tangent'] = np.array(discrete_tangent)

    
    #plot_aerofoil(aero.cons['x'],aero.cons['y'],aero.cons['slope']) # plots aerofoil shape

    s = [0]
    for n in range(1, len(aero.cons['x'])):
        s.append(s[n-1]+(np.sqrt((aero.cons['x'][n]-aero.cons['x'][n-1])**2 + (aero.cons['y'][n]-aero.cons['y'][n-1])**2)))
    aero.cons['s'] = s
    
    return aero

def lengths(aero:object):
    '''Calculates ds for use when integrating pressure from each tapping along aerofoil surface.

    Parameters
    ----------
    constants: object
               Object to contain constants.
    
    Returns
    -------
    object
        Constants object now containing ds data under key: 'tappings_int_lengths'.
    '''
    lengths = []
    s = aero.cons['s']
    for i in enumerate(aero.cons['x/c_values']):
        if i[0] == 0 or i[0] == 6:
            start_s = 0
        else:
            start_s = 0.5*(s[int(i[1]*10000)] - s[int(aero.cons['x/c_values'][i[0]-1]*10000)]) + s[int(aero.cons['x/c_values'][i[0]-1]*10000)]
        if i[0] == 5 or i[0] == 11:
            end_s = s[len(s)-1]
        else:
            end_s = 0.5*(s[int(aero.cons['x/c_values'][i[0]+1]*10000)] - s[int(i[1]*10000)]) + s[int(i[1]*10000)]
        
        ds = end_s - start_s
        lengths.append(ds)
    
    aero.cons['tappings_int_lengths'] = lengths

    return aero

