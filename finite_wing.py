import csv
import numpy as np
import matplotlib.pyplot as plt
import pandas as pd

def readfile(wing:object, filenum:int):
    '''Reads and calculates wing data from balance .csv files.

    Parameters
    ----------
    wing : object
           Object to contain wing data and constants,
    filenum: int
             Integer describing which file should be read.
    
    Returns
    -------
    object
        Object containing wing data and constants
    '''

    filename = 'data_files/finite_wing_lab/' + str(filenum).zfill(2) + ".csv"
    data = csv.reader(open(filename, 'r'), delimiter=",")
    col1, col2 = [], []

    for row in data:
        col1.append(row[0])
        col2.append(row[1])

    wing.spec['alpha_deg'] = float(col2[0])
    wing.spec['alpha_rad'] = wing.spec['alpha_deg']*np.pi/180
    wing.spec['u_inf'] = float(col2[1])
    wing.spec['temp_K'] = float(col2[3]) + 273
    wing.spec['ambient_pressure'] = float(col2[4]) * 100
    wing.spec['pressure_dynamic'] = float(col2[2])/1000*wing.cons['rho_water']*wing.cons['g']
    wing.spec['rho'] = wing.spec['pressure_dynamic']*2/wing.spec['u_inf']**2
    wing.spec['rho'] = wing.spec['ambient_pressure']/287/wing.spec['temp_K']

    wing.spec['mu'] = 1.715e-5 * (wing.spec['temp_K']/273)**1.5 * (273 + 110.4) / (wing.spec['temp_K'] + 110.4)
    wing.spec['nu'] = wing.spec['mu']/wing.spec['rho']

    df = pd.read_csv(filename, skiprows=7)
    wing.spec['up'] = np.array(df['Lift(N)'].tolist()).mean()
    wing.spec['side'] = np.array(df['Side(N)'].tolist()).mean()
    wing.spec['back'] = np.array(df['Drag(N)'].tolist()).mean()
    wing.spec['roll'] = np.array(df['Roll(Nm)'].tolist()).mean()
    wing.spec['pitch'] = np.array(df['Pitch(Nm)'].tolist()).mean()
    wing.spec['yaw'] = np.array(df['Yaw(Nm)'].tolist()).mean()

    a = [[np.cos(wing.spec['alpha_rad']), np.sin(wing.spec['alpha_rad'])], # correct for turntable rotation
         [-np.sin(wing.spec['alpha_rad']), np.cos(wing.spec['alpha_rad'])]]
    b = [wing.spec['side'], wing.spec['back']]

    wing.spec['lift'], wing.spec['drag'] = np.linalg.solve(a, b)
    wing.spec['lift'], wing.spec['drag'], wing.spec['yaw'] = -2*wing.spec['lift'], 2*wing.spec['drag'], -2*wing.spec['yaw']
    wing.spec['alpha_deg'], wing.spec['alpha_rad'] = -wing.spec['alpha_deg'], -wing.spec['alpha_rad']
    wing.spec['cm'] = wing.spec['yaw'] /(0.5*wing.spec['rho']*wing.cons['area']*wing.cons['chord']*wing.spec['u_inf']**2)
    wing.spec['cl'] = wing.spec['lift']/(0.5*wing.spec['rho']*wing.cons['area']*wing.spec['u_inf']**2)
    wing.spec['cd'] = wing.spec['drag']/(0.5*wing.spec['rho']*wing.cons['area']*wing.spec['u_inf']**2)

    return wing