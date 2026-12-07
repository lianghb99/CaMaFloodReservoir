"""
    预处理GDW水库数据集
"""
import os
import numpy as np
import pandas as pd
import geopandas as gpd
    
def MatchReservoirDam(reservoirfile_filepath, damfile_filepath, outfile_filedir):
    #   1 读取数据
    reservoirfile = gpd.read_file(reservoirfile_filepath)
    damfile = gpd.read_file(damfile_filepath)  
    #   2 获取中国区域的数据
    reservoirfile = reservoirfile[reservoirfile["COUNTRY"] == "China"]
    damfile = damfile[damfile["COUNTRY"] == "China"]
    #   3 提取数据
    outfile = reservoirfile[["GDW_ID", "RES_NAME", "YEAR_DAM", "LONG_DAM", "LAT_DAM", "LONG_RIV", "LAT_RIV", "CAP_REP", "CATCH_REP"]].copy()
    #   4 处理经纬度信息
    outfile["LAT_DAM"] = outfile["LAT_DAM"].replace(0, np.nan)
    outfile["LONG_DAM"] = outfile["LONG_DAM"].replace(0, np.nan)
    outfile["LAT"] = outfile.apply(lambda row: row["LAT_DAM"] if not pd.isna(row["LAT_DAM"]) else row["LAT_RIV"], axis=1)
    outfile["LON"] = outfile.apply(lambda row: row["LONG_DAM"] if not pd.isna(row["LONG_DAM"]) else row["LONG_RIV"], axis=1)
    #   5 处理数据
    outfile = outfile[["GDW_ID", "RES_NAME", "YEAR_DAM", "LON", "LAT", "CAP_REP", "CATCH_REP"]]
    outfile.columns = ['GRAND_ID','DAM_NAME','DAM_YEAR','LONG_DD','LAT_DD','CAP_MCM','CATCH_SKM']
    #   4 数据保存
    outfile.to_csv(os.path.join(outfile_filedir, "GDWInfo.csv"), index=False)

if __name__ == "__main__":
    #   1 基础设置
    GDWreservoirsfile_filepath = "/hydata01/lianghb21/ReservoirCDRD/data/GDW/GDW_reservoirs_v1_0.shp"
    GDWdamsfile_filepath = "/hydata01/lianghb21/ReservoirCDRD/data/GDW/GDW_barriers_v1_0.shp"
    outfile_filedir = "/hydata01/lianghb21/ReservoirCDRD/scriptv5/output/CaMa_Flood_Reservoir/GDW/"
    if not os.path.exists(outfile_filedir):
        os.makedirs(outfile_filedir)
    #   2 合并处理reservoirs和dam的数据
    MatchReservoirDam(GDWreservoirsfile_filepath, GDWdamsfile_filepath, outfile_filedir)
