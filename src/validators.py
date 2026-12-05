import csv
def check_for_missing_data(file_data):
    
    records_data_missing = []
    if not file_data:
        return []
    else:
        keys_list = list(file_data[0].keys())    
        for row in file_data:
            missing_data = False 
            for key in keys_list:
                if not row[key]:
                    missing_data = True

            if missing_data:
                records_data_missing.append(row)

    return records_data_missing
