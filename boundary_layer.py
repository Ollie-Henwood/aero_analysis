import csv
import numpy as np
import matplotlib.pyplot as plt
import pandas as pd

def readfile(bound:object, filenum:int):
    '''Reads and calculates boundary layer data from .csv files.

    Parameters
    ----------
    bound : object
            Object to contain data and constants,
    filenum: int
             Integer describing which file should be read.
    
    Returns
    -------
    object
        Object containing boundary layer data and constants
    '''

    filename = 'data_files/boundary_layer_lab/' + str(filenum).zfill(2) + ".csv"
    data = csv.reader(open(filename, 'r'), delimiter=",")
    bound.spec['file_num'] = filenum

    col1, col2 = [], []

    for row in data:
        col1.append(row[0])
        col2.append(row[1])

    names = col1[5:len(col1)]
    values = col2[5:len(col2)]

    bound.spec['manometer_angle_deg'] = float(col2[1])
    bound.spec['manometer_angle_rad'] = bound.spec['manometer_angle_deg']*np.pi/180
    bound.spec['static_pressure_height'] = float(col2[2])/1000  # in meters H2O
    bound.spec['total_pressure_height'] = float(col2[3])/1000 # in meters H2O
    bound.spec['micrometer_offset'] = float(col2[4])/1000 # in m

    bound.spec['y'] = np.array(names).astype(float)/1000 # in m
    bound.spec['manometer_heights'] = np.array(values).astype(float)/1000 # in m

    delta_h = bound.spec['total_pressure_height']-bound.spec['static_pressure_height']
    bound.spec['u_inf'] = np.sqrt(delta_h/(0.5 * (bound.cons['rho']/bound.cons['rho_water']) * (1/(bound.cons['g']*np.cos(bound.spec['manometer_angle_rad'])))))

    u = []
    for i in enumerate(bound.spec['manometer_heights']):
        delta_h = i[1]-bound.spec['static_pressure_height']
        px = np.sqrt(delta_h/(0.5 * (bound.cons['rho']/bound.cons['rho_water']) * (1/(bound.cons['g']*np.cos(bound.spec['manometer_angle_rad'])))))
        u.append(px)
    
    bound.spec['u'] = np.array(u)
    bound.spec['u/u_inf'] = bound.spec['u']/bound.spec['u_inf']
    bound.spec['delta'] = np.interp(0.99,bound.spec['u/u_inf'],bound.spec['y'])
    bound.spec['y/delta'] = bound.spec['y']/bound.spec['delta']
    
    bound.spec['reynolds'] = bound.spec['u_inf']*bound.cons['x_location']/bound.cons['nu']

    #bound.spec['tau_w'] = 1000*mu_air*(u[1]-u[0])/(y[1]-y[0])
    #bound.spec['Cf'] = tau_w/(0.5*rho_air*Uinf*Uinf)

    bound = clean_data(bound)

    bound.spec['displacement_thick'] = np.trapezoid(1-bound.spec['u/u_inf'],bound.spec['y'])
    bound.spec['momentum_thick'] = np.trapezoid(bound.spec['u/u_inf']*(1-bound.spec['u/u_inf']),bound.spec['y'])
    bound.spec['H'] = bound.spec['displacement_thick']/bound.spec['momentum_thick']

    bound.spec['CF'] = 2*bound.spec['momentum_thick']/bound.cons['x_location']
    bound.spec['drag/span'] = bound.spec['CF']*0.5*bound.cons['rho']*bound.cons['x_location']*bound.spec['u_inf']**2

    return bound

def laminar_profile(bound:object):
    '''Generates a Blasius lamimar BL profile.

    Parameters
    ----------
    bound : object
            Object to contain data and constants,
    
    Returns
    -------
    object
        Object containing boundary layer data and constants
    '''

    bound.cons['y/delta_lam'] = np.linspace(0, 1, 1000)
    bound.cons['u/uinf_lam'] = bound.cons['y/delta_lam']*(2-bound.cons['y/delta_lam'])

    return bound

def turbulent_profile(bound:object, n:int):
    '''Generates a turbulent power law BL profile.

    Parameters
    ----------
    bound : object
            Object to contain data and constants,
    n: int
       Exponent to use; eg. n=7.
    
    Returns
    -------
    object
        Object containing boundary layer data and constants
    '''

    bound.cons['y/delta_turb'] = np.linspace(0, 1, 1000)
    bound.cons['u/uinf_turb'] = bound.cons['y/delta_turb']**(1/n)

    u_inf = np.linspace(0, 30, 1000)
    bound.cons['Re,x'] = u_inf*bound.cons['x_location']/bound.cons['nu']
    bound.cons['Cf,x'] = 0.059/(bound.cons['Re,x']**0.2)

    return bound

def clean_data(bound):
    'Returns bound object without parameters exceeding u_inf or delta'

    goners = np.where(bound.spec['u/u_inf'] > 1)
    bound.spec['u/u_inf'] = np.delete(bound.spec['u/u_inf'], goners)
    bound.spec['y/delta'] = np.delete(bound.spec['y/delta'], goners)
    bound.spec['y'] = np.delete(bound.spec['y'], goners)

    goners = np.where(bound.spec['y/delta'] > 1)
    bound.spec['u/u_inf'] = np.delete(bound.spec['u/u_inf'], goners)
    bound.spec['y/delta'] = np.delete(bound.spec['y/delta'], goners)
    bound.spec['y'] = np.delete(bound.spec['y'], goners)
    return bound