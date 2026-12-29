import csv
from datetime import datetime
with open("practice-data.csv","r",newline="",encoding="utf-8") as file:
    print("Reading File: practice-data.csv")
    reader = csv.DictReader(file)
    total_records = 0
    invalid_records=0
    error_log = []
    valid_records=[]
    for row in reader:
        total_records += 1
        is_valid=True
        try:
            quantity = int(row["quantity"])

            if quantity <= 0:
                invalid_records += 1
                is_valid=False
                print("invalid quantity: ",row["invoice_id"])
                error_log.append(row["invoice_id"]+": invalid quantity")
            unit_price= float(row["unit_price"])
            if unit_price<0:
                invalid_records +=1
                is_valid=False
                print("invalid unit price: ",row["invoice_id"])
                error_log.append(row["invoice_id"]+": invalid unit price")
            tax_rate= float(row["tax_rate"])
            if tax_rate<0 or tax_rate>100:
                invalid_records+=1
                is_valid=False
                print("Invalid tax rate: ",row["invoice_id"])
                error_log.append(row["invoice_id"]+": invalid tax rate")
            invoice_date=datetime.fromisoformat(row["date"])
        except ValueError:
         invalid_records += 1
         is_valid = False
         print("Missing or invalid data:", row["invoice_id"])
         error_log.append(row["invoice_id"] + ": Missing or invalid data")
        if is_valid:
            valid_records.append(row)
    with open("output.csv","w",newline="",encoding="utf-8")as output_file:
        writer=csv.DictWriter(output_file,fieldnames=reader.fieldnames)
        writer.writeheader()
        writer.writerows(valid_records)       
    with open("error_log.txt","w",
              encoding="utf-8") as log_file:
        for error in error_log:
            log_file.write(error+"\n")

    print("\nTotal records: ",total_records)
    print("\nInvalid records",invalid_records)
    print("\nError details: ",error_log)