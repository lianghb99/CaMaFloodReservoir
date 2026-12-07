"""
    裁剪径流
"""
import os
import subprocess
from multiprocessing import Process

def RunCMD(cmd, message):
    p = subprocess.Popen(cmd, shell=True)
    p.wait()
    print(f"Finished: {cmd}")


def ClipFile(origfile_filedir, beginyear, endyear, lat_n, lat_s, lon_w, lon_e, outfile_filedir):
    #   1 读取文件
    origfile_files = os.listdir(origfile_filedir)
    origfile_files = [file for file in origfile_files for year in range(beginyear, endyear+1) if f"outflw{year}" in file]
    origfile_files.sort()
    #   2 裁剪文件
    count = 0
    for file in origfile_files:
        origfile_filepath = os.path.join(origfile_filedir, file)
        target_filepath = os.path.join(outfile_filedir, file)
        cmd = f"cdo sellonlatbox,{lon_w},{lon_e},{lat_s},{lat_n} {origfile_filepath} {target_filepath}"
        message = f"Finished {file}"
        p = Process(target=RunCMD, args=(cmd, message))
        p.start()
        count += 1
        if count >= 10:
            p.join()
            count = 0
    


if __name__ == "__main__":
    #   1 基础设置
    discharge_filedir = "/tera02/zhangsl/cama-flood/cama_v4.10/out/src_nat_06min/"
    beginyear = 1981
    endyear = 2010
    lat_n = 54
    lat_s = 18
    lon_w = 73
    lon_e = 136
    outfile_filedir = "/hydata01/lianghb21/ReservoirCDRD/output/CaMa_Flood_Discharge/"
    if not os.path.exists(outfile_filedir):
        os.makedirs(outfile_filedir)
    #   2 裁剪文件
    ClipFile(discharge_filedir, beginyear, endyear, lat_n, lat_s, lon_w, lon_e, outfile_filedir)










