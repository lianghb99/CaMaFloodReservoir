"""
    制作水库读取文件
"""
import os
import numpy as np
import pandas as pd

def CRADInfoFile(infofile_filepath, outfile_filepath):
    #   1 读取数据
    infofile = pd.read_csv(infofile_filepath, encoding="utf-8-sig")
    #   2 数据排序 按照CRDID和GDWID排序
    infofile = infofile.sort_values(by=["CRDID", "GDWID"], ascending=[True, True])
    #   3 生成新ID -> 直接1-N
    infofile["CRADID"] = np.arange(1, len(infofile) + 1)
    #   4 提取数据
    outfile = infofile[["CRADID", "Res_name", "Year_dam", "Lon_dam", "Lat_dam", "Lon_poly", "Lat_poly", "Cap_total", "Catch_skm"]].copy()
    #   5 处理经纬度信息
    outfile["LAT"] = outfile.apply(lambda row: row["Lat_dam"] if not pd.isna(row["Lat_dam"]) else row["Lat_poly"], axis=1)
    outfile["LON"] = outfile.apply(lambda row: row["Lon_dam"] if not pd.isna(row["Lon_dam"]) else row["Lon_poly"], axis=1)
    #   6 处理数据
    outfile = outfile[["CRADID", "Res_name", "Year_dam", "LON", "LAT", "Cap_total", "Catch_skm"]]
    outfile.columns = ['GRAND_ID','DAM_NAME', "DAM_YEAR", 'LONG_DD','LAT_DD','CAP_MCM','CATCH_SKM']
    #   5 数据保存
    outfile.to_csv(os.path.join(outfile_filepath, "CRADInfo.csv"), index=False)


if __name__ == "__main__":
    #   1 基础设置
    CDRDinfofile_filepath = "/hydata01/lianghb21/ReservoirCDRD/scriptreview/result/CRAD/checked/CRADInfoGeo.csv"
    outfile_filedir = "/hydata01/lianghb21/ReservoirCDRD/scriptreview/result/CaMa_Flood_Reservoir/CRAD/"
    if not os.path.exists(outfile_filedir):
        os.makedirs(outfile_filedir)
    #   2 制作数据 CRAD
    CRADInfoFile(CDRDinfofile_filepath, outfile_filedir)