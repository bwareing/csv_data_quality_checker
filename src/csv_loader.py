import csv
def csv_reader(data_file):
    file_content = []
    
    try : 
        with open(data_file, "r") as f:
            data = csv.DictReader(f)
            if not data.fieldnames:
                print("csv has no header names")
                return []

            first_row = next(data,None) 
            if first_row is None:
                print("Fields have no data")
                return []
            file_content.append(first_row)

            for row in data:
                file_content.append(row)
    except FileNotFoundError: 
        print('Not valid file path')
    return file_content
