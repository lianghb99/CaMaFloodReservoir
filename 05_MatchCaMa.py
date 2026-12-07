"""
    match data 
"""
import os
import pandas as pd

def MatchCaMaFloodFiles(infofile_filepath, outfile_filedir):
    infofile = pd.read_csv(infofile_filepath, skiprows=[0])
    infofile["H22K"] = (infofile["totalsto_mcm"] - infofile["norsto_mcm"]) / infofile["uparea_cama"]
    infofileCaMa = infofile[["GRAND_ID", "DAM_NAME", "DAM_YEAR", "LONG_DD", "LAT_DD", "uparea_cama", "ix", "iy", 
                    "consto_mcm", "norsto_mcm", "fldsto_mcm", "totalsto_mcm", "H22K", "Qn_CMS", "Qf_CMS"]]
    infofileCaMa["consto_mcm"] = infofileCaMa["consto_mcm"].round(12)
    infofileCaMa["norsto_mcm"] = infofileCaMa["norsto_mcm"].round(12)
    infofileCaMa["fldsto_mcm"] = infofileCaMa["fldsto_mcm"].round(12)
    infofileCaMa["totalsto_mcm"] = infofileCaMa["totalsto_mcm"].round(12)
    infofileCaMa["H22K"] = infofileCaMa["H22K"].round(12)
    infofileCaMa["Qn_CMS"] = infofileCaMa["Qn_CMS"].round(12)
    infofileCaMa["Qf_CMS"] = infofileCaMa["Qf_CMS"].round(12)
    infofileCaMa.to_csv(os.path.join(outfile_filedir, "dam_params.csv"), index=False, header=True)
    with open(os.path.join(outfile_filedir, "dam_params.csv"), 'r') as f:
        reader = pd.read_csv(f, header=None)
        data = [row for row in reader.values]
    new_row = [f"{len(data)-1}", "NDAMS"]
    data.insert(0, new_row)
    with open(os.path.join(outfile_filedir, "dam_params.csv"), 'w', newline='') as f:
        writer = pd.DataFrame(data)
        writer.to_csv(f, index=False, header=False)
            

if __name__ == "__main__":
    #   1 setting
    infofile_filepath = "/hydata01/lianghb21/ReservoirCDRD/scriptreview/result/CaMa_Flood_Reservoir/CRAD/dam_params_reg_06min_china.csv"
    outfile_filedir = "/hydata01/lianghb21/ReservoirCDRD/scriptreview/result/CaMa_Flood_Reservoir/CRAD/"
    if not os.path.exists(outfile_filedir):
        os.makedirs(outfile_filedir)
    #   2 match data
    MatchCaMaFloodFiles(infofile_filepath, outfile_filedir)