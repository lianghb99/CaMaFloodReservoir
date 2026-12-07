# to estimate flood control voluse from ReGeom data

import multiprocessing
from datetime import datetime
from datetime import date
import os
import numpy as np
import pandas as pd
import sys
from dateutil.relativedelta import relativedelta
import warnings

# ignore FutureWarning messages
warnings.filterwarnings("ignore", category=FutureWarning)

# suppress SettingWithCopyWarning
pd.options.mode.chained_assignment = None  # default='warn'


class dam_storage_Class:
   
    def __init__(self, namelist):

        self.name     = 'dam_storage_Class'
        self.version  = '0.1'
        self.release  = '0.1'
        self.date     = 'May 2023'
        self.author   = 'Shulei Zhang, zhangshlei@mail.sysu.edu.cn'   

        #-- read namelist
        self.ptag             =       namelist['General'    ]['Para_Tag'        ]
        self.debug            =       namelist['General'    ]['Debug_Tag'       ]
        self.CRDpath          =       namelist['dam_basicInfo']['GRanD_If'      ] 
        # self.GRSADdir         =       namelist['dam_storage']['GRSADdir'        ]
        # self.ReGeomdir        =       namelist['dam_storage']['ReGeomdir'       ]
        # self.ReGeom_ErrorFile =       namelist['dam_storage']['ReGeom_ErrorFile']
        self.savedir          =       namelist['General'    ]['Save_Dir'        ]
        self.ncores           =   int(namelist['General'    ]['Num_Cores'       ])
        self.pc_fld           = float(namelist['dam_storage']['Pc_Fld'          ])
        self.pc_nor           = float(namelist['dam_storage']['Pc_Nor'          ])
        self.pc_con           = float(namelist['dam_storage']['Pc_Con'          ])

        self.damfile          = self.savedir + '/damloc.csv'
        self.outfile          = self.savedir + '/damsto.csv'

        self.grand            = pd.read_csv(self.damfile,header=1)
        self.ndams            = self.grand.shape[0]
        # self.error            = pd.read_csv(self.ReGeom_ErrorFile)

  
    def process_dam(self,i):
        gr       = self.grand.iloc[i:i+1]
        nm       = gr['GRAND_ID'].values[0]
        totalsto = gr['CAP_MCM'].values[0] 

        fld_area, fld_sto = np.nan, np.nan
        nor_area, nor_sto = np.nan, np.nan
        con_area, con_sto = np.nan, np.nan

        ## read timeseries file -----
        data = pd.read_csv(self.CRDpath)
        data = data[data['GRAND_ID'] == nm]["CATCH_SKM"]
        fld_area = np.percentile(data, self.pc_fld)
        nor_area = np.minimum(np.percentile(data, self.pc_nor), fld_area*0.9)
        con_area = np.minimum(np.percentile(data, 1),      nor_area*0.9)  
        if self.debug:
            print('fld_area_org', fld_area,'nor_area_org', nor_area,'con_area_org', con_area)

        fld_sto = totalsto * self.pc_fld/100
        nor_sto = totalsto * self.pc_nor/100
        con_sto = totalsto * self.pc_con/100

        if self.debug:
            print('fld_sto', fld_sto,'nor_sto', nor_sto,'con_sto', con_sto)
                
        ## save data                
        df_i = [nm, totalsto, fld_sto, nor_sto, con_sto, fld_area, nor_area, con_area]

        return df_i

    def est_sto_by_area(self, fld_area,regeom,totalsto):
        # sto_max = 0
        fld_sto = 0
        for i in range(len(regeom)):
            rg = regeom.iloc[i:i+1]
            if rg['Area'].values[0] < fld_area:
                continue
            elif rg['Area'].values[0] == fld_area:
                #fld_sto = rg['Storage'].values[0]
                fld_sto = np.mean(regeom.query('Area == @fld_area')['Storage'])
                sto_max = np.mean(regeom.query('Area == @fld_area')['Storage'])

                adj     = totalsto / regeom['Storage'].values[-1]       
                fld_sto = fld_sto * adj
                # ext_sto = totalsto - fld_sto
                break
            
            elif rg['Area'].values[0] > fld_area:
                rg_p    = regeom.iloc[i-1:i]
                sto_min, area_min = rg_p['Storage'].values[0], rg_p['Area'].values[0]
                sto_max, area_max =   rg['Storage'].values[0],   rg['Area'].values[0]
        
                fld_sto = sto_min + (sto_max - sto_min) * (fld_area - area_min) / (area_max - area_min)
        
                # adj = error_i['V_GRanD_mcm'].values[0] / error_i['V_est_mcm'].values[0]
                adj     = totalsto / regeom['Storage'].values[-1]         
                fld_sto = fld_sto * adj
                # ext_sto = totalsto - fld_sto
                break       
        return fld_sto

    def main_func(self):
        if self.ptag:
            pool = multiprocessing.Pool(self.ncores)
            save_list = pool.map(self.process_dam, range(self.ndams))
        else:
            save_list = []
            for inp in range(self.ndams):
                save_temp = self.process_dam(inp)
                save_list.append(save_temp)
        # save data
        out_vars = ['GRAND_ID', 'totalsto_mcm', 'fldsto_mcm', 'norsto_mcm', 'consto_mcm', 'fldarea', 'norarea','conarea']
        out_data = pd.DataFrame(save_list, columns = out_vars)
        # delete nan
        out_data = out_data.dropna()
        out_data = out_data.sort_values(by=out_data.columns[0])
        # print(out_data)
        out_data.to_csv(self.outfile, index=False)

        
