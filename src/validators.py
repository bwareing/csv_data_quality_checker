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
                if  row[key] is None or row[key] == "":
                    missing_data = True

            if missing_data:
                records_data_missing.append(row)

    return records_data_missing

def check_for_duplicate_values(file_data,coulmn_name):
    duplicte_list = []
    file_data_set = set()

    for i in file_data:
        if i[coulmn_name] not in file_data_set:
            file_data_set.add(i[coulmn_name])
        else:
            duplicte_list.append(i)

    return duplicte_list
