import numpy as np
from matplotlib import pyplot as plt
import infinite_wing, finite_wing, boundary_layer, xflr5


def plot_cl_alpha(aero:object, wing:object, xflr:object):
    '''Plots graph of Cl versus Alpha for all tests.
    Includes 2 Pi line.'''
    plt.figure(dpi=200)
    alfas_deg, cls = [],[]
    for i in range(0,18,2):
        aero = infinite_wing.readfile(aero, i)
        alfas_deg.append(aero.spec['alpha_deg'])
        cls.append(aero.spec['cl'])
        aero = infinite_wing.readfile(aero, i+1)
        cls[len(cls)-1] = 0.5*(cls[len(cls)-1] + aero.spec['cl'])
    plt.plot(alfas_deg, cls, 'bx', label='Infinite Wing Lab')

    alfas_deg, cls = [],[]
    for i in range(0, 32):
        wing = finite_wing.readfile(wing, i)
        alfas_deg.append(wing.spec['alpha_deg'])
        cls.append(wing.spec['cl'])
    cl, alpha = [],[]
    i = 0
    while i <= len(alfas_deg):
        try:
            if alfas_deg[i] == alfas_deg[i+1] == alfas_deg[i+2] == alfas_deg[i+3] == alfas_deg[i+4] == alfas_deg[i+5]:
                cl.append((cls[i]+cls[i+1]+cls[i+2]+cls[i+3]+cls[i+4]+cls[i+5])/6)
                i=i+5
            elif alfas_deg[i] == alfas_deg[i+1] == alfas_deg[i+2] == alfas_deg[i+3] == alfas_deg[i+4]:
                cl.append((cls[i]+cls[i+1]+cls[i+2]+cls[i+3]+cls[i+4])/5)
                i=i+4
            elif alfas_deg[i] == alfas_deg[i+1] == alfas_deg[i+2] == alfas_deg[i+3]:
                cl.append((cls[i]+cls[i+1]+cls[i+2]+cls[i+3])/4)
                i=i+3
            elif alfas_deg[i] == alfas_deg[i+1] == alfas_deg[i+2]:
                cl.append((cls[i]+cls[i+1]+cls[i+2])/3)
                i=i+2
            elif alfas_deg[i] == alfas_deg[i+1]:
                cl.append((cls[i]+cls[i+1])/2)
                i=i+1
            else:
                cl.append(cls[i])
            alpha.append(alfas_deg[i])
        except IndexError:
            pass
        i = i+1
    plt.plot(alpha, cl, 'r+', label='Finite Wing Lab')

    plt.plot(xflr.spec['llt_alpha'], xflr.spec['llt_CL'], label='XFLR5 - LLT (3D)')
    #plt.plot(xflr.spec['vlm_alpha'], xflr.spec['vlm_CL'], label='VLM')
    #plt.plot(xflr.spec['vlm2_alpha'], xflr.spec['vlm2_CL'], label='VLM2')
    #plt.plot(xflr.spec['panel_alpha'], xflr.spec['panel_CL'], label='Panel')
    plt.plot(xflr.spec['foil_alpha'], xflr.spec['foil_CL'], label='XFOIL (2D)')

    plt.plot(np.linspace(-10, 15, 2), np.linspace(-10, 15, 2)*np.pi**2*2/180, 'k--', label='$ a_0 = 2 \pi$')

    r = 1
    x, y = np.array(alpha), np.array(cl)

    goners = np.where(x > 17)
    y = np.delete(y, goners)
    x = np.delete(x, goners)

    from scipy.optimize import curve_fit

    def func(x,m):
        return  x*m
    
    popt, pcov = curve_fit(func,x,y)

    m = popt[0]

    plt.plot(np.linspace(-5, 15, 2), np.linspace(-5, 15, 2)*m, 'g--', label='$ a = '+str(round(m*180/np.pi, 3))+'$')
    plt.grid()
    plt.xlabel(r'$ \alpha $')
    plt.ylabel('$C_l$')
    plt.ylim(-1,1.5)
    plt.legend()
    plt.show()

def plot_cd_alpha(aero:object, wing:object, xflr:object):
    '''Plots graph of Cd versus Alpha for all tests.'''
    alfas_deg, cds = [],[]
    plt.figure(dpi=200)

    for i in range(0,18,2):
        aero = infinite_wing.readfile(aero, i)
        alfas_deg.append(aero.spec['alpha_deg'])
        cds.append(aero.spec['cd'])
        aero = infinite_wing.readfile(aero, i+1)
        cds[len(cds)-1] = 0.5*(cds[len(cds)-1] + aero.spec['cd'])
    plt.plot(alfas_deg, cds, 'bx', label='Infinite Wing Lab')

    alfas_deg, cds = [],[]
    for i in range(0, 32):
        wing = finite_wing.readfile(wing, i)
        alfas_deg.append(wing.spec['alpha_deg'])
        cds.append(wing.spec['cd'])
    cd, alpha = [],[]
    i = 0
    while i <= len(alfas_deg):
        try:
            if alfas_deg[i] == alfas_deg[i+1] == alfas_deg[i+2] == alfas_deg[i+3] == alfas_deg[i+4] == alfas_deg[i+5]:
                cd.append((cds[i]+cds[i+1]+cds[i+2]+cds[i+3]+cds[i+4]+cds[i+5])/6)
                i=i+5
            elif alfas_deg[i] == alfas_deg[i+1] == alfas_deg[i+2] == alfas_deg[i+3] == alfas_deg[i+4]:
                cd.append((cds[i]+cds[i+1]+cds[i+2]+cds[i+3]+cds[i+4])/5)
                i=i+4
            elif alfas_deg[i] == alfas_deg[i+1] == alfas_deg[i+2] == alfas_deg[i+3]:
                cd.append((cds[i]+cds[i+1]+cds[i+2]+cds[i+3])/4)
                i=i+3
            elif alfas_deg[i] == alfas_deg[i+1] == alfas_deg[i+2]:
                cd.append((cds[i]+cds[i+1]+cds[i+2])/3)
                i=i+2
            elif alfas_deg[i] == alfas_deg[i+1]:
                cd.append((cds[i]+cds[i+1])/2)
                i=i+1
            else:
                cd.append(cds[i])
            alpha.append(alfas_deg[i])
        except IndexError:
            pass
        i = i+1
    plt.plot(alpha, cd, 'r+', label='Finite Wing Lab')
    
    plt.plot(xflr.spec['llt_alpha'], xflr.spec['llt_CD'], label='XFLR5 - LLT (3D)')
    #plt.plot(xflr.spec['vlm_alpha'], xflr.spec['vlm_CD'], label='VLM')
    #plt.plot(xflr.spec['vlm2_alpha'], xflr.spec['vlm2_CD'], label='VLM2')
    #plt.plot(xflr.spec['panel_alpha'], xflr.spec['panel_CD'], label='Panel')
    plt.plot(xflr.spec['foil_alpha'], xflr.spec['foil_CD'], label='XFOIL (2D)')
    
    plt.grid()
    plt.xlabel(r'$ \alpha $')
    plt.ylabel('$C_d$')
    plt.legend()
    plt.xlim(-10, 20)
    plt.ylim(0, 0.15)
    plt.show()

def plot_cl_cd(aero:object, wing:object, xflr:object):
    '''Plots graph of Cl versus Alpha for all tests.
    Includes 2 Pi line.'''
    plt.figure(dpi=200)
    alfas_deg, cls, cds = [],[],[]
    for i in range(0,18,2):
        aero = infinite_wing.readfile(aero, i)
        alfas_deg.append(aero.spec['alpha_deg'])
        cls.append(aero.spec['cl'])
        cds.append(aero.spec['cd'])
        aero = infinite_wing.readfile(aero, i+1)
        cls[len(cls)-1] = 0.5*(cls[len(cls)-1] + aero.spec['cl'])
        cds[len(cds)-1] = 0.5*(cds[len(cds)-1] + aero.spec['cd'])
    plt.plot(cds, cls, 'bx', label='Infinite Wing Lab')

    alfas_deg, cls = [],[]
    for i in range(0, 32):
        wing = finite_wing.readfile(wing, i)
        alfas_deg.append(wing.spec['alpha_deg'])
        cls.append(wing.spec['cl'])
    cl, alpha = [],[]
    i = 0
    while i <= len(alfas_deg):
        try:
            if alfas_deg[i] == alfas_deg[i+1] == alfas_deg[i+2] == alfas_deg[i+3] == alfas_deg[i+4] == alfas_deg[i+5]:
                cl.append((cls[i]+cls[i+1]+cls[i+2]+cls[i+3]+cls[i+4]+cls[i+5])/6)
                i=i+5
            elif alfas_deg[i] == alfas_deg[i+1] == alfas_deg[i+2] == alfas_deg[i+3] == alfas_deg[i+4]:
                cl.append((cls[i]+cls[i+1]+cls[i+2]+cls[i+3]+cls[i+4])/5)
                i=i+4
            elif alfas_deg[i] == alfas_deg[i+1] == alfas_deg[i+2] == alfas_deg[i+3]:
                cl.append((cls[i]+cls[i+1]+cls[i+2]+cls[i+3])/4)
                i=i+3
            elif alfas_deg[i] == alfas_deg[i+1] == alfas_deg[i+2]:
                cl.append((cls[i]+cls[i+1]+cls[i+2])/3)
                i=i+2
            elif alfas_deg[i] == alfas_deg[i+1]:
                cl.append((cls[i]+cls[i+1])/2)
                i=i+1
            else:
                cl.append(cls[i])
            alpha.append(alfas_deg[i])
        except IndexError:
            pass
        i = i+1
    
    alfas_deg, cds = [],[]
    for i in range(0, 32):
        wing = finite_wing.readfile(wing, i)
        alfas_deg.append(wing.spec['alpha_deg'])
        cds.append(wing.spec['cd'])
    cd, alpha = [],[]
    i = 0
    while i <= len(alfas_deg):
        try:
            if alfas_deg[i] == alfas_deg[i+1] == alfas_deg[i+2] == alfas_deg[i+3] == alfas_deg[i+4] == alfas_deg[i+5]:
                cd.append((cds[i]+cds[i+1]+cds[i+2]+cds[i+3]+cds[i+4]+cds[i+5])/6)
                i=i+5
            elif alfas_deg[i] == alfas_deg[i+1] == alfas_deg[i+2] == alfas_deg[i+3] == alfas_deg[i+4]:
                cd.append((cds[i]+cds[i+1]+cds[i+2]+cds[i+3]+cds[i+4])/5)
                i=i+4
            elif alfas_deg[i] == alfas_deg[i+1] == alfas_deg[i+2] == alfas_deg[i+3]:
                cd.append((cds[i]+cds[i+1]+cds[i+2]+cds[i+3])/4)
                i=i+3
            elif alfas_deg[i] == alfas_deg[i+1] == alfas_deg[i+2]:
                cd.append((cds[i]+cds[i+1]+cds[i+2])/3)
                i=i+2
            elif alfas_deg[i] == alfas_deg[i+1]:
                cd.append((cds[i]+cds[i+1])/2)
                i=i+1
            else:
                cd.append(cds[i])
            alpha.append(alfas_deg[i])
        except IndexError:
            pass
        i = i+1

    plt.plot(cd, cl, 'r+', label='Finite Wing Lab')

    plt.plot(xflr.spec['llt_CD'], xflr.spec['llt_CL'], label='XFLR5 - LLT (3D)')
    #plt.plot(xflr.spec['vlm_alpha'], xflr.spec['vlm_CL'], label='VLM')
    #plt.plot(xflr.spec['vlm2_alpha'], xflr.spec['vlm2_CL'], label='VLM2')
    #plt.plot(xflr.spec['panel_alpha'], xflr.spec['panel_CL'], label='Panel')
    plt.plot(xflr.spec['foil_CD'], xflr.spec['foil_CL'], label='XFOIL (2D)')

    plt.grid()
    plt.xlabel(r'$ C_d $')
    plt.ylabel('$C_l$')
    plt.legend()
    plt.xlim(0, .12)
    plt.ylim(-1, 1.5)
    plt.show()

def plot_cd_cl2(aero:object, wing:object, xflr:object):
    '''Plots graph of Cl versus Alpha for all tests.
    Includes 2 Pi line.'''
    plt.figure(dpi=200)

    alfas_deg, cls = [],[]
    for i in range(0, 32):
        wing = finite_wing.readfile(wing, i)
        alfas_deg.append(wing.spec['alpha_deg'])
        cls.append(wing.spec['cl'])
    cl, alpha = [],[]
    i = 0
    while i <= len(alfas_deg):
        try:
            if alfas_deg[i] == alfas_deg[i+1] == alfas_deg[i+2] == alfas_deg[i+3] == alfas_deg[i+4] == alfas_deg[i+5]:
                cl.append((cls[i]+cls[i+1]+cls[i+2]+cls[i+3]+cls[i+4]+cls[i+5])/6)
                i=i+5
            elif alfas_deg[i] == alfas_deg[i+1] == alfas_deg[i+2] == alfas_deg[i+3] == alfas_deg[i+4]:
                cl.append((cls[i]+cls[i+1]+cls[i+2]+cls[i+3]+cls[i+4])/5)
                i=i+4
            elif alfas_deg[i] == alfas_deg[i+1] == alfas_deg[i+2] == alfas_deg[i+3]:
                cl.append((cls[i]+cls[i+1]+cls[i+2]+cls[i+3])/4)
                i=i+3
            elif alfas_deg[i] == alfas_deg[i+1] == alfas_deg[i+2]:
                cl.append((cls[i]+cls[i+1]+cls[i+2])/3)
                i=i+2
            elif alfas_deg[i] == alfas_deg[i+1]:
                cl.append((cls[i]+cls[i+1])/2)
                i=i+1
            else:
                cl.append(cls[i])
            alpha.append(alfas_deg[i])
        except IndexError:
            pass
        i = i+1
    
    alfas_deg, cds = [],[]
    for i in range(0, 32):
        wing = finite_wing.readfile(wing, i)
        alfas_deg.append(wing.spec['alpha_deg'])
        cds.append(wing.spec['cd'])
    cd, alpha = [],[]
    i = 0
    while i <= len(alfas_deg):
        try:
            if alfas_deg[i] == alfas_deg[i+1] == alfas_deg[i+2] == alfas_deg[i+3] == alfas_deg[i+4] == alfas_deg[i+5]:
                cd.append((cds[i]+cds[i+1]+cds[i+2]+cds[i+3]+cds[i+4]+cds[i+5])/6)
                i=i+5
            elif alfas_deg[i] == alfas_deg[i+1] == alfas_deg[i+2] == alfas_deg[i+3] == alfas_deg[i+4]:
                cd.append((cds[i]+cds[i+1]+cds[i+2]+cds[i+3]+cds[i+4])/5)
                i=i+4
            elif alfas_deg[i] == alfas_deg[i+1] == alfas_deg[i+2] == alfas_deg[i+3]:
                cd.append((cds[i]+cds[i+1]+cds[i+2]+cds[i+3])/4)
                i=i+3
            elif alfas_deg[i] == alfas_deg[i+1] == alfas_deg[i+2]:
                cd.append((cds[i]+cds[i+1]+cds[i+2])/3)
                i=i+2
            elif alfas_deg[i] == alfas_deg[i+1]:
                cd.append((cds[i]+cds[i+1])/2)
                i=i+1
            else:
                cd.append(cds[i])
            alpha.append(alfas_deg[i])
        except IndexError:
            pass
        i = i+1
    x, y = np.array(cl)**2, np.array(cd) - 0.02

    goners = np.where(y > .1)
    y = np.delete(y, goners)
    x = np.delete(x, goners)

    plt.plot(x, y, 'r+', label='Finite Wing Lab')

    from scipy.optimize import curve_fit

    def func(x,m):
        return  x*m
    
    popt, pcov = curve_fit(func,x,y)

    m = popt[0]

    plt.plot(np.linspace(0, 1, 100), func(np.linspace(0, 1, 100), m), label='$y = mx$, $m = '+ str(round(m, 4))+'$')

    plt.plot(np.array(xflr.spec['llt_CL'])**2, np.array(xflr.spec['llt_CD']) - 0.02, label='XFLR5 - LLT (3D)')
    #plt.plot(xflr.spec['vlm_alpha'], xflr.spec['vlm_CL'], label='VLM')
    #plt.plot(xflr.spec['vlm2_alpha'], xflr.spec['vlm2_CL'], label='VLM2')
    #plt.plot(xflr.spec['panel_alpha'], xflr.spec['panel_CL'], label='Panel')

    plt.grid()
    plt.xlabel(r'$ C_l^2 $')
    plt.ylabel('$C_D - 0.02$')
    plt.legend()
    plt.xlim(-0.1, 1.2 )
    #plt.ylim(0, .1)
    plt.show()

def plot_eff_alpha(aero:object, wing:object, xflr:object):
    '''Plots graph of Cl versus Alpha for all tests.
    Includes 2 Pi line.'''
    alfas_deg, eff = [],[]
    plt.figure(dpi=200)

    for i in range(0,18,2):
        aero = infinite_wing.readfile(aero, i)
        alfas_deg.append(aero.spec['alpha_deg'])
        eff.append(aero.spec['cl']/aero.spec['cd'])
        aero = infinite_wing.readfile(aero, i+1)
        eff[len(eff)-1] = 0.5*(eff[len(eff)-1] + aero.spec['cd'])
    #plt.plot(alfas_deg, eff, 'bx', label='Infinite Wing Lab')

    alfas_deg, cls = [],[]
    for i in range(0, 32):
        wing = finite_wing.readfile(wing, i)
        alfas_deg.append(wing.spec['alpha_deg'])
        cls.append(wing.spec['cl'])
    cl, alpha = [],[]
    i = 0
    while i <= len(alfas_deg):
        try:
            if alfas_deg[i] == alfas_deg[i+1] == alfas_deg[i+2] == alfas_deg[i+3] == alfas_deg[i+4] == alfas_deg[i+5]:
                cl.append((cls[i]+cls[i+1]+cls[i+2]+cls[i+3]+cls[i+4]+cls[i+5])/6)
                i=i+5
            elif alfas_deg[i] == alfas_deg[i+1] == alfas_deg[i+2] == alfas_deg[i+3] == alfas_deg[i+4]:
                cl.append((cls[i]+cls[i+1]+cls[i+2]+cls[i+3]+cls[i+4])/5)
                i=i+4
            elif alfas_deg[i] == alfas_deg[i+1] == alfas_deg[i+2] == alfas_deg[i+3]:
                cl.append((cls[i]+cls[i+1]+cls[i+2]+cls[i+3])/4)
                i=i+3
            elif alfas_deg[i] == alfas_deg[i+1] == alfas_deg[i+2]:
                cl.append((cls[i]+cls[i+1]+cls[i+2])/3)
                i=i+2
            elif alfas_deg[i] == alfas_deg[i+1]:
                cl.append((cls[i]+cls[i+1])/2)
                i=i+1
            else:
                cl.append(cls[i])
            alpha.append(alfas_deg[i])
        except IndexError:
            pass
        i = i+1
    
    alfas_deg, cds = [],[]
    for i in range(0, 32):
        wing = finite_wing.readfile(wing, i)
        alfas_deg.append(wing.spec['alpha_deg'])
        cds.append(wing.spec['cd'])
    cd, alpha = [],[]
    i = 0
    while i <= len(alfas_deg):
        try:
            if alfas_deg[i] == alfas_deg[i+1] == alfas_deg[i+2] == alfas_deg[i+3] == alfas_deg[i+4] == alfas_deg[i+5]:
                cd.append((cds[i]+cds[i+1]+cds[i+2]+cds[i+3]+cds[i+4]+cds[i+5])/6)
                i=i+5
            elif alfas_deg[i] == alfas_deg[i+1] == alfas_deg[i+2] == alfas_deg[i+3] == alfas_deg[i+4]:
                cd.append((cds[i]+cds[i+1]+cds[i+2]+cds[i+3]+cds[i+4])/5)
                i=i+4
            elif alfas_deg[i] == alfas_deg[i+1] == alfas_deg[i+2] == alfas_deg[i+3]:
                cd.append((cds[i]+cds[i+1]+cds[i+2]+cds[i+3])/4)
                i=i+3
            elif alfas_deg[i] == alfas_deg[i+1] == alfas_deg[i+2]:
                cd.append((cds[i]+cds[i+1]+cds[i+2])/3)
                i=i+2
            elif alfas_deg[i] == alfas_deg[i+1]:
                cd.append((cds[i]+cds[i+1])/2)
                i=i+1
            else:
                cd.append(cds[i])
            alpha.append(alfas_deg[i])
        except IndexError:
            pass
        i = i+1
    x, y = np.array(alpha), np.array(cl)/np.array(cd)

    goners = np.where(x > 19)
    y = np.delete(y, goners)
    x = np.delete(x, goners)

    plt.plot(x, y, 'r+', label='Finite Wing Lab')

    plt.plot(xflr.spec['llt_alpha'], xflr.spec['llt_CL']/xflr.spec['llt_CD'], label='XFLR5 - LLT (3D)')
    #plt.plot(xflr.spec['vlm_alpha'], xflr.spec['vlm_CL'], label='VLM')
    #plt.plot(xflr.spec['vlm2_alpha'], xflr.spec['vlm2_CL'], label='VLM2')
    #plt.plot(xflr.spec['panel_alpha'], xflr.spec['panel_CL'], label='Panel')
    #plt.plot(xflr.spec['foil_alpha'], xflr.spec['foil_CL']/xflr.spec['foil_CD'], label='XFOIL (2D)')

    plt.grid()
    plt.xlabel(r'$\alpha$')
    plt.ylabel('$C_L/C_D$')
    plt.legend()
    plt.xlim(-5, 20)
    #plt.ylim(0, .1)
    plt.show()

def plot_cm_alpha(wing:object, xflr:object):
    '''Plots graph of Cm versus Alpha for finite wing and xflr5.'''

    alfas_deg, cms = [],[]
    for i in range(0, 32):
        wing = finite_wing.readfile(wing, i)
        alfas_deg.append(wing.spec['alpha_deg'])
        cms.append(wing.spec['cm'])
    cm, alpha = [],[]
    i = 0
    while i <= len(alfas_deg):
        try:
            if alfas_deg[i] == alfas_deg[i+1] == alfas_deg[i+2] == alfas_deg[i+3] == alfas_deg[i+4] == alfas_deg[i+5]:
                cm.append((cms[i]+cms[i+1]+cms[i+2]+cms[i+3]+cms[i+4]+cms[i+5])/6)
                i=i+5
            elif alfas_deg[i] == alfas_deg[i+1] == alfas_deg[i+2] == alfas_deg[i+3] == alfas_deg[i+4]:
                cm.append((cms[i]+cms[i+1]+cms[i+2]+cms[i+3]+cms[i+4])/5)
                i=i+4
            elif alfas_deg[i] == alfas_deg[i+1] == alfas_deg[i+2] == alfas_deg[i+3]:
                cm.append((cms[i]+cms[i+1]+cms[i+2]+cms[i+3])/4)
                i=i+3
            elif alfas_deg[i] == alfas_deg[i+1] == alfas_deg[i+2]:
                cm.append((cms[i]+cms[i+1]+cms[i+2])/3)
                i=i+2
            elif alfas_deg[i] == alfas_deg[i+1]:
                cm.append((cms[i]+cms[i+1])/2)
                i=i+1
            else:
                cm.append(cms[i])
            alpha.append(alfas_deg[i])
        except IndexError:
            pass
        i = i+1
    plt.plot(alpha, cm, 'r+', label='Finite Wing Lab')

    plt.plot(xflr.spec['llt_alpha'], xflr.spec['llt_Cm'], label='XFLR5 - LLT (3D)')
    #plt.plot(xflr.spec['vlm_alpha'], xflr.spec['vlm_Cm'], label='VLM')
    #plt.plot(xflr.spec['vlm2_alpha'], xflr.spec['vlm2_Cm'], label='VLM2')
    #plt.plot(xflr.spec['panel_alpha'], xflr.spec['panel_Cm'], label='Panel')
    plt.plot(xflr.spec['foil_alpha'], xflr.spec['foil_Cm'], label='XFOIL (2D)')

    plt.grid()
    plt.xlabel(r'$ \alpha $')
    plt.ylabel('$C_m$')
    plt.legend()
    plt.show()

def plot_y_u_comparison(bound:object, n:list):
    '''Plots graph of y/delta vs u/u_inf for all tests.'''
    plt.figure(dpi=200)
    for i in range(0,12):
        bound = boundary_layer.readfile(bound, i)
        bound = boundary_layer.clean_data(bound)
        plt.plot(bound.spec['u/u_inf'], bound.spec['y/delta'], 'x')
    
    for i in enumerate(n):
        boundary_layer.turbulent_profile(bound, i[1])
        plt.plot(bound.cons['u/uinf_turb'], bound.cons['y/delta_turb'], label='Power Law, n = '+str(i[1]))
    from scipy.optimize import curve_fit

    #Let us define a function of the power law...
    def func(yd,n):
        return  yd**(1/n)

    #We only need to do the fitting till the edge of the boundary layer.
    #Otherwise, the fitting will not work well.
    #Let's find the first point at the edge of the boundary layer


    #This is last index that is within the boundary layer... 

    #We use this curvefit to find "n" by only fitting within the boundary layer
    y, u = [],[]
    for n in range(0,12):
        bound = boundary_layer.readfile(bound, 8)
        bound = boundary_layer.clean_data(bound)
        y.append(bound.spec['y/delta'].tolist())
        u.append(bound.spec['u/u_inf'].tolist())
    y = np.array(y).flatten()
    u = np.array(u).flatten()
    popt, pcov = curve_fit(func,y,u)

    n = popt[0]

    boundary_layer.turbulent_profile(bound, n)
    #plt.plot(bound.cons['u/uinf_turb'], bound.cons['y/delta_turb'], label='Power Law, n = '+str(n))

    plt.grid()
    plt.xlabel(r'$ U/U_{\infty} $')
    plt.ylabel(r'$ y/\delta $')
    plt.legend()
    plt.show()

def plot_y_u_normalised(bound:object):
    '''Plots graph of y/delta vs u/u_inf for all tests.'''
    plt.figure(dpi=200)
    for i in range(0,12):
        bound = boundary_layer.readfile(bound, i)
        plt.plot(bound.spec['u/u_inf'], bound.spec['y/delta'])
    plt.grid()
    plt.xlabel(r'$ U/U_{\infty} $')
    plt.ylabel(r'$ y/\delta $')
    plt.xlim(0.4, 1)
    plt.ylim(0, 1)
    plt.legend()
    plt.show()

def plot_CF_Re(bound:object):
    '''Plots graph of y/delta vs u/u_inf for all tests.'''
    plt.figure(dpi=200)
    for i in range(0,12):
        bound = boundary_layer.readfile(bound, i)
        plt.plot(bound.spec['reynolds'], bound.spec['CF'], 'x')
    plt.grid()
    plt.xlabel(r'$ Re $')
    plt.ylabel(r'$ C_F $')
    #plt.xlim(0.4, 1)
    #plt.ylim(0, 1)
    plt.legend()
    plt.show()

def plot_y_u_blasius(bound:object):
    '''Plots graph of y/delta vs u/u_inf for blasius profile only.'''
    plt.figure()
    boundary_layer.laminar_profile(bound)
    plt.plot(bound.cons['u/uinf_lam'], bound.cons['y/delta_lam'], label='Blasius')

    plt.grid()
    plt.xlabel(r'$ U/U_{\infty} $')
    plt.ylabel(r'$ y/\delta $')
    plt.legend()
    plt.show()

def plot_y_u_power_law(bound:object, n:int):
    '''Plots graph of y/delta vs u/u_inf for power law profile only.'''
    plt.figure()
    boundary_layer.turbulent_profile(bound, n)
    plt.plot(bound.cons['u/uinf_lam'], bound.cons['y/delta_lam'], label='Power Law, n = '+str(n))

    plt.grid()
    plt.xlabel(r'$ U/U_{\infty} $')
    plt.ylabel(r'$ y/\delta $')
    plt.legend()
    plt.show()

def plot_xlfr5_CL(xflr:object):
    '''Plots graph of CL for XFLR5 wing simulations'''
    plt.figure()
    plt.plot(xflr.spec['llt_alpha'], xflr.spec['llt_CL'], label='XFLR5 - LLT (3D)')
    #plt.plot(xflr.spec['vlm_alpha'], xflr.spec['vlm_CL'], label='VLM')
    #plt.plot(xflr.spec['vlm2_alpha'], xflr.spec['vlm2_CL'], label='VLM2')
    #plt.plot(xflr.spec['panel_alpha'], xflr.spec['panel_CL'], label='Panel')
    plt.grid()
    plt.xlabel(r'$ \alpha $')
    plt.ylabel('$C_L$')
    plt.legend()
    plt.show()

def plot_xlfr5_CD(xflr:object):
    '''Plots graph of CD for XFLR5 wing simulations'''
    plt.figure()
    plt.plot(xflr.spec['llt_alpha'], xflr.spec['llt_CD'], label='XFLR5 - LLT (3D)')
    #plt.plot(xflr.spec['vlm_alpha'], xflr.spec['vlm_CD'], label='VLM')
    #plt.plot(xflr.spec['vlm2_alpha'], xflr.spec['vlm2_CD'], label='VLM2')
    #plt.plot(xflr.spec['panel_alpha'], xflr.spec['panel_CD'], label='Panel')
    plt.grid()
    plt.xlabel(r'$ \alpha $')
    plt.ylabel('$C_D$')
    plt.legend()
    plt.show()

def plot_xlfr5_Cm(xflr:object):
    '''Plots graph of Cm for XFLR5 wing simulations'''
    plt.figure()
    plt.plot(xflr.spec['llt_alpha'], xflr.spec['llt_Cm'], label='XFLR5 - LLT (3D)')
    #plt.plot(xflr.spec['vlm_alpha'], xflr.spec['vlm_Cm'], label='VLM')
    #plt.plot(xflr.spec['vlm2_alpha'], xflr.spec['vlm2_Cm'], label='VLM2')
    #plt.plot(xflr.spec['panel_alpha'], xflr.spec['panel_Cm'], label='Panel')
    plt.grid()
    plt.xlabel(r'$ \alpha $')
    plt.ylabel('$C_m$')
    plt.legend()
    plt.show()

def plot_cp_dist(aero:object, filenum:int):
    aero = infinite_wing.readfile(aero, filenum)
    def forward(x):
        return -x
    def inverse(x):
        return -x

    plt.figure()
    plt.scatter(aero.cons['x/c_values'][0:6],aero.spec['tappings_cp'][0:6],label='Infinite Wing - Upper')
    plt.scatter(aero.cons['x/c_values'][6:12],aero.spec['tappings_cp'][6:12],label='Infinite Wing - Lower')
    plt.xlabel(r'$x/c$')
    plt.ylabel(r'$C_p$')
    plt.yscale('function', functions=(forward, inverse))
    plt.grid()
    plt.legend()
    plt.show()

def plot_compare_cp_dist_4(aero:object, xflr:object):
    def forward(x):
        return -x
    def inverse(x):
        return -x

    plt.figure()
    xflr = xflr5.cp_distribution(xflr, 4)
    plt.plot(xflr.spec['x_upper'], xflr.spec['cpv_upper'], label='XFoil - Upper')
    plt.plot(xflr.spec['x_lower'], xflr.spec['cpv_lower'], label='XFoil - Lower')

    aero = infinite_wing.readfile(aero, 10)
    xc = aero.spec['tappings_cp']
    aero = infinite_wing.readfile(aero, 11)
    xc = 0.5*(xc + aero.spec['tappings_cp'])
    plt.plot(aero.cons['x/c_values'][0:6],xc[0:6], 'bx', label='Infinite Wing - Lower')
    plt.plot(aero.cons['x/c_values'][6:12],xc[6:12], 'rx', label='Infinite Wing - Upper')
    plt.xlabel(r'$x/c$')
    plt.ylabel(r'$C_p$')
    plt.yscale('function', functions=(forward, inverse))
    plt.grid()
    plt.legend()
    plt.show()

def plot_compare_cp_dist_8(aero:object, xflr:object):
    def forward(x):
        return -x
    def inverse(x):
        return -x

    plt.figure()
    xflr = xflr5.cp_distribution(xflr, 8)
    plt.plot(xflr.spec['x_upper'], xflr.spec['cpv_upper'], label='XFoil - Upper')
    plt.plot(xflr.spec['x_lower'], xflr.spec['cpv_lower'], label='XFoil - Lower')

    aero = infinite_wing.readfile(aero, 12)
    xc = aero.spec['tappings_cp']
    aero = infinite_wing.readfile(aero, 13)
    xc = 0.5*(xc + aero.spec['tappings_cp'])
    plt.plot(aero.cons['x/c_values'][0:6],xc[0:6], 'bx', label='Infinite Wing - Lower')
    plt.plot(aero.cons['x/c_values'][6:12],xc[6:12], 'rx', label='Infinite Wing - Upper')
    plt.xlabel(r'$x/c$')
    plt.ylabel(r'$C_p$')
    plt.yscale('function', functions=(forward, inverse))
    plt.grid()
    plt.legend()
    plt.show()

def plot_bl_CF_Re(bound:object):
    '''Plots graph of CF vs Reynolds for Boundary layer lab.'''
    plt.figure()
    for i in range(0,12):
        bound = boundary_layer.readfile(bound, i)
        plt.plot(bound.spec['reynolds'], bound.spec['CF'], 'o', label=i)

    
    bound = boundary_layer.turbulent_profile(bound,7)
    plt.plot(bound.cons['Re,x'], bound.cons['Cf,x'], label='')
    
    plt.grid()
    plt.xlabel(r'$ Re $')
    plt.ylabel(r'$ C_F $')
    #plt.xscale('log')
    plt.legend()
    plt.show()

def plot_bl_cd_Re(bound:object):
    '''Plots graph of CF vs Reynolds for Boundary layer lab.'''
    plt.figure()
    bound = boundary_layer.turbulent_profile(bound,7)
    plt.plot(bound.cons['Re,x'], bound.cons['Cf,x'], label='')
    
    plt.grid()
    plt.xlabel(r'$ Re $')
    plt.ylabel(r'$ C_F $')
    #plt.xscale('log')
    plt.legend()
    plt.show()


def plot_aerofoil(aero):
    plt.figure()
    plt.plot(aero.cons['x'],aero.cons['y'],label='y')
    plt.plot(aero.cons['x'],aero.cons['y_lower'],label='y - lower')
    plt.plot(aero.cons['x'],aero.cons['slope'],label='dy/dx')
    plt.plot(aero.cons['x'],aero.cons['slope_lower'],label='dy/dx - lower')
    plt.plot(aero.cons['x/c_values']*aero.cons['chord'], aero.cons['discrete_slope'], 'o')
    plt.legend()
    plt.show()
