
import os
import sys
import time
os.sys.path.append('./library/')
import read_nml as nml
from dam_basicInfo import dam_basicInfo_Class
from dam_discharge import dam_discharge_Class
from dam_storage import dam_storage_Class
# from dam_wuse_irrig_Class import dam_wuse_Class

# read namelist
namelist = nml.read_namelist('./dam_CRAD.nml')

# dam_basicInfo
print("\n")
print("Start dam_basicInfo...")
start_time = time.time()
mainf = dam_basicInfo_Class(namelist)
mainf.main_func()
print("End dam_basicInfo...")
print("--- %s seconds ---" % (time.time() - start_time))

# dam_discharge
print("\n\n\n")
print("Start dam_discharge...")
start_time = time.time()
mainf = dam_discharge_Class(namelist)
mainf.main_func()
print("End dam_discharge...")
print("--- %s seconds ---" % (time.time() - start_time))

# dam_storage
print("\n\n\n")
print("Start dam_storage...")
start_time = time.time()
mainf = dam_storage_Class(namelist)
mainf.main_func()
print("End dam_storage...")
print("--- %s seconds ---" % (time.time() - start_time))
print(start_time)