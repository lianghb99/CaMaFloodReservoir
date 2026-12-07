
import os
import sys
import time
os.sys.path.append('./library/')
import read_nml as nml
from dam_wuse_irrig import dam_wuse_Class

# read namelist
namelist = nml.read_namelist('./dam_CRAD.nml')

# dam_wuse
print("\n\n\n")
print("Start dam_wuse...")
start_time = time.time()
mainf = dam_wuse_Class(namelist)
p = mainf.main_function()
print("End dam_wuse...")
print("--- %s seconds ---" % (time.time() - start_time))