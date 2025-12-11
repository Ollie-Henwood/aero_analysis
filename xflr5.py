import csv
import numpy as np
import matplotlib.pyplot as plt
import pandas as pd

def readfile(xflr:object):
    '''Reads and calculates wing data from xflr .csv files.

    Parameters
    ----------
    xflr : object
           Object to contain data and constants,

    Returns
    -------
    object
        Object containing XFLR5 data and constants
    '''

    root = 'data_files/xflr5/'
    LLT = pd.read_csv(str(root) + "T1-20_0 m_s-LLT.csv")
    alpha, Beta, CL, CDi, CDv, CD, CY, Cl, Cm, Cn, Cni, QInf, XCP = LLT.columns  # column names
    xflr.spec['llt_alpha'] = LLT[alpha]
    xflr.spec['llt_CL'] = LLT[CL]
    xflr.spec['llt_CD'] = LLT[CD]
    xflr.spec['llt_Cm'] = LLT[Cm]

    VLM = pd.read_csv(str(root) + "T1-25_0 m_s-VLM1.csv")
    alpha, Beta, CL, CDi, CDv, CD, CY, Cl, Cm, Cn, Cni, QInf, XCP = VLM.columns  # column names
    xflr.spec['vlm_alpha'] = VLM[alpha]
    xflr.spec['vlm_CL'] = VLM[CL]
    xflr.spec['vlm_CD'] = VLM[CD]
    xflr.spec['vlm_Cm'] = VLM[Cm]

    VLM2 = pd.read_csv(str(root) + "T1-25_0 m_s-VLM2.csv")
    alpha, Beta, CL, CDi, CDv, CD, CY, Cl, Cm, Cn, Cni, QInf, XCP = VLM2.columns  # column names
    xflr.spec['vlm2_alpha'] = VLM2[alpha]
    xflr.spec['vlm2_CL'] = VLM2[CL]
    xflr.spec['vlm2_CD'] = VLM2[CD]
    xflr.spec['vlm2_Cm'] = VLM2[Cm]

    panel = pd.read_csv(str(root) + "T1-25_0 m_s-Panel.csv")
    alpha, Beta, CL, CDi, CDv, CD, CY, Cl, Cm, Cn, Cni, QInf, XCP = panel.columns  # column names
    xflr.spec['panel_alpha'] = panel[alpha]
    xflr.spec['panel_CL'] = panel[CL]
    xflr.spec['panel_CD'] = panel[CD]
    xflr.spec['panel_Cm'] = panel[Cm]

    foil = pd.read_csv(str(root) + "T1_Re0.540_M0.00_N9.0.csv")
    alpha,CL,CD,CDp,Cm,Top_Xtr,Bot_Xtr,Cpmin,Chinge,XCp,e,f = foil.columns
    xflr.spec['foil_alpha'] = foil[alpha]
    xflr.spec['foil_CL'] = foil[CL]
    xflr.spec['foil_CD'] = foil[CDp]
    xflr.spec['foil_Cm'] = foil[Cm]

    return xflr

def cp_distribution(xflr:object, alpha:int):
    '''Reads and calculates pressure distribution data from .csv files.

    Parameters
    ----------
    xflr : object
           Object to contain data and constants,

    Returns
    -------
    object
        Object containing XFLR5 data and constants
    '''

    input = pd.read_csv("data_files/xflr5/cp-alfa="+str(alpha)+".csv")

    aa,ab,ac,ad,ae = input.columns # column names
    x = input[aa]
    cpi = input[ab]
    cpv = input[ac]

    xflr.spec['x_upper'] = x[0:50]
    xflr.spec['x_lower'] = x[49:]

    xflr.spec['cpi_upper'] = cpi[0:50]
    xflr.spec['cpi_lower'] = cpi[49:]

    xflr.spec['cpv_upper'] = cpv[0:50]
    xflr.spec['cpv_lower'] = cpv[49:]

    return xflr
