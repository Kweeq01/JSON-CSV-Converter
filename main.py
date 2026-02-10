import json, csv
import os
from colorama import Fore, Style

# --- из json в csv ---
def json_to_csv(myfile, output_file="CsvFile.csv"):
    if not myfile.endswith('.json'):
        print(Fore.RED + 'Error: to convert to CSV, you need a file with the extension .json' + Style.RESET_ALL)
        return
    
    if not os.path.exists(myfile):
        print(Fore.RED + 'Error: file not found' + Style.RESET_ALL)
        return
    
    try:
        with open(myfile, encoding='utf-8') as f:
            templates = json.load(f)

        if not isinstance(templates, list) or not templates:
            print(Fore.RED + 'Error: JSON must contain a list of objects' + Style.RESET_ALL)
            return

        with open(output_file, mode='w', newline='', encoding='utf-8') as file:  
            writer = csv.DictWriter(file, fieldnames=templates[0].keys())  
            writer.writeheader()  
            writer.writerows(templates)

        print(Fore.GREEN + f'Successfully converted to {output_file}' + Style.RESET_ALL)
    except Exception as e:
        print(Fore.RED + f'Error when processing JSON: {e}' + Style.RESET_ALL)


# --- из csv в json ---
def csv_to_json(myfile, output_file="JsonFile.json"):
    if not myfile.endswith('.csv'):
        print(Fore.RED + 'Error: to convert to JSON, you need a file with the extension .csv' + Style.RESET_ALL)
        return
    
    if not os.path.exists(myfile):
        print(Fore.RED + 'Error: file not found' + Style.RESET_ALL)
        return
    
    try:
        with open(myfile, mode='r', newline='', encoding='utf-8') as csvfile:
            data = list(csv.DictReader(csvfile))

        if not data:
            print(Fore.RED + 'Error: CSV file is empty' + Style.RESET_ALL)
            return
            
        with open(output_file, mode='w', encoding='utf-8') as jsonfile:  
            json.dump(data, jsonfile, indent=4, ensure_ascii=False)

        print(Fore.GREEN + f'Successfully converted to {output_file}' + Style.RESET_ALL)
    except Exception as e:
        print(Fore.RED + f'Error when processing CSV: {e}' + Style.RESET_ALL)


# --- Меню ---
def main():
    while True:
        print('\nSelect an action')
        print('1 - Convert JSON → CSV')
        print('2 - Convert CSV → JSON')
        print('0 - Exit')

        try:
            choice = int(input('Your choice: '))
        except ValueError:
            print(Fore.RED + 'Error: you need to enter a number.\n' + Style.RESET_ALL)
            continue

        if choice == 0:
            print(Fore.GREEN + "Exiting the program." + Style.RESET_ALL)
            break
        elif choice == 1:
            myfile = input('Enter the path to the JSON file: ')
            output = input('Enter the name of the output CSV file (Enter = CsvFile.csv): ') or "CsvFile.csv"

            if not output.lower().endswith('.csv'):
                output += '.csv'

            json_to_csv(myfile, output)
        elif choice == 2:
            myfile = input('Enter the path to the CSV file: ')
            output = input('Enter the name of the output JSON file (Enter = JsonFile.json): ') or "JsonFile.json"

            if not output.lower().endswith('.json'):
                output += '.json'

            csv_to_json(myfile, output)
        else:
            print(Fore.RED + "There is no such action, try again..\n" + Style.RESET_ALL)
            continue


if __name__ == "__main__":
    main()