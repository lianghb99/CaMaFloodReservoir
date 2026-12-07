import calendar
from datetime import datetime
import os
import numpy as np
import pandas as pd
import csv
import sys
from collections import defaultdict


#### initial setting =======================================
f_dir = '/hydata01/lianghb21/ReservoirCDRD/scriptreview/result/CaMa_Flood_Reservoir/CRAD/'
tag = 'reg_06min_china'

damloc_file      = f_dir + '/damloc.csv'
damflow_file     = f_dir + '/damflow.csv'
damsto_file      = f_dir + '/damsto.csv'
# damfcperiod_file = '/result/damfcperiod.csv'
output_file = f_dir + '/dam_params_' + tag + '.csv'

# GRAND_ID,DamName,DamLon,DamLat,upreal,DamIX,DamIY,MAIN_USE,YEAR,FldVol_mcm,ConVol_mcm,TotalVol_mcm,fldsto/uparea,Qn,Qf,STFC,NDFC,STOP

#### read file =======================================
# damloc = pd.read_csv(damloc_file, usecols=['GRAND_ID','DAM_NAME','LONG_DD','LAT_DD','ix','iy','uparea_cama','MAIN_USE'], skiprows=[0])
damloc = pd.read_csv(damloc_file, usecols=['GRAND_ID','DAM_NAME','DAM_YEAR','LONG_DD','LAT_DD','ix','iy','uparea_cama'], skiprows=[0])
print(damloc)
damflow = pd.read_csv(damflow_file, usecols=['GRAND_ID','Qn_CMS','Qf_CMS'])
print(damflow)
damsto = pd.read_csv(damsto_file, usecols=['GRAND_ID','totalsto_mcm','fldsto_mcm','norsto_mcm','consto_mcm'])
print(damsto)

damdata = pd.merge(damloc, damflow)
damdata = pd.merge(damdata, damsto)

# delate damdata['Qn_CMS']<1的行
damdata = damdata[damdata['Qn_CMS'] >= 0.01]
# print(damdata)
damdata['ix'] = damdata['ix'].astype(int)
damdata['iy'] = damdata['iy'].astype(int)

# save output
damdata.to_csv(output_file, index=None)

# add the first row
with open(output_file, 'r') as f:
    reader = csv.reader(f)
    data = [row for row in reader]
new_row = [f"{len(data) - 1}", "NDAMS"]
data.insert(0, new_row)
with open(output_file, 'w', newline='') as f:
    writer = csv.writer(f)
    writer.writerows(data)
