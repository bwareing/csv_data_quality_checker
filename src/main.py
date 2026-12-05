from csv_loader import csv_reader
from vailidators import check_for_missing_data
def main():
    print("=================================\n")
    print("        CSV DATA QUALITY CHECKER       \n")
    print("===================================\n")
    print("Starting data quality valadtion......\n")
    print("=======================================\n")
    data_file = input("Enter file path to be checked: ")
    file_data = csv_reader(data_file)
    if len (file_data) == 0:
        print("file is empty")
    elif not file_data[0].keys():
        print("No coulumns found")
    else:
        print("good file\n")
        print(f'Total records {len(file_data)}\n')
        print(f'Columns: {file_data[0].keys()}')
    
    print("==================================\n")
    print("Running indepth valadtion")
    print("===================================\n")
    print("Complete record check\n")
    check_for_missing_data(file_data)
    if len (file_data) == 0:
        print("No records to check empty file")
    elif len (records_data_missing) > 0:
        print(f'Number of imcompleted records {len(records_data_missing)}')
    else:
        print("all records completed")

    
if __name__ == "__main__":
    main()
