from csv_loader import csv_reader
import vailidators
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
        return
    elif not file_data[0].keys():
        print("No coulumns found")
        return
    else:
        print("good file\n")
        print(f'Total records {len(file_data)}\n')
        print(f'Columns: {file_data[0].keys()}')
    
    print("==================================\n")
    print("Running indepth valadtion")
    print("===================================\n")
    print("Complete record check\n")
    records_data_missing = vailidators.check_for_missing_data(file_data)
    if len (file_data) == 0:
        print("No records to check empty file")
    elif len (records_data_missing) > 0:
        print(f'Number of imcompleted records {len(records_data_missing)}')
    else:
        print("all records completed")

    print("====================================\n")
    print("checking for duplicate ids\n")
    print("=====================================\n")
    
   

    if len (file_data) == 0:
        print("no coulumns to check: ")
    else:
        repeat = True
        while repeat == True:
            coulmn_name = input("what coulmun  are we checking")

            vaild_coulumn = None

            for coulmn in file_data[0].keys():

                if coulmn.lower() == coulmn_name.lower():
                    vaild_coulumn = coulmn
                    break

            if vaild_coulumn:

                duplicte_list = vailidators.check_for_duplicate_values(file_data, vaild_coulumn)

                if not duplicte_list:
                    print("no duplicates")
                else:
                    print(f'Duplicate id found: {len(duplicte_list)}')
                    for _ in duplicte_list:
                        print(f'{_}\n')
            else:
                print("Invaild cloumn")


            continue_checking = input("Would you like to check another column? (Y/N): ")

            if continue_checking.upper() != "Y":
                repeat = False

    
if __name__ == "__main__":
    main()
