
import csv

def extract_table(input_path):
    """
    Extract the expression table from a GEO SOFT file.

    Parameters:
        input_path (str): Path to the SOFT file.

    Returns:
        list[list[str]]: Table represented as a list of rows.
    """

    table = []
    # states
    copying = False # for starting copying
    found_table = False # to check presence of !dataset_table_begin

    with open(input_path, "r") as infile:

        for line in infile: # for line in infile is essentially Python's more efficient version of repeatedly calling readline()

            line = line.strip()

            if line == "!dataset_table_begin":
                copying = True
                found_table = True
                continue

            if line == "!dataset_table_end":
                break

            if copying:
                row = line.split("\t")
                table.append(row)

    if not found_table:
        return None # print nothing, this allows room for development and optimization
    
    return table
    


def write_csv(table, output_path):
    """
    Write a table (list of lists) to a CSV file.

    Parameters:
        table (list[list[str]]): The data to write.
        output_path (str): Path of the output CSV.
    """

    with open(output_path, "w", newline="") as outfile:

        writer = csv.writer(outfile)

        for row in table:
            writer.writerow(row)

    print(f"CSV saved to: {output_path}")




def extract_metadata(input_path):
    """
    Extract the metadata text from a GEO SOFT file.

    Parameters:
        input_path (str): Path to the SOFT file.

    Returns:
        list[list[str]]: Table represented as a list of rows.
    """
    table = [ ["Sample_ID","Cell_Line","Particle","Recovery","Replicate","Description"] ]

    found_table=False

    Sample_Prefix="#GSM"

    with open(input_path, "r") as infile:

        for line in infile: # for line in infile is essentially Python's more efficient version of repeatedly calling readline()

            line = line.strip()

            if line.startswith(Sample_Prefix):
                found_table=True

                row=[]

                lineBreak=line.split(";")

                iden_shortdes=lineBreak[0]
                longdes=lineBreak[1]

                identity_code=(iden_shortdes.split("="))[0]
                identity_code=identity_code.strip()
                identity=identity_code[1:]
                row.append(identity)

                left = iden_shortdes.split(":")
                short_des = left[1].split("-")
                for des in short_des:
                    des=des.strip()
                    if des=="time":
                        continue
                    row.append(des)

                long_des=(longdes.split(":"))[1]
                long_des=long_des.strip()
                row.append(long_des)

                table.append(row)

    if not found_table:
        return None
    
    return table


def clean_expression(input_csv, output_csv):

    with open(input_csv, "r", newline="") as infile:

        reader = csv.reader(infile)
        
        try:
            header = next(reader)
        except StopIteration:
            print ("CSV file not found.")
            return None

        expected_columns = len(header)
        
        with open(output_csv, "w", newline="") as outfile:

            writer = csv.writer(outfile)
            writer.writerow(header)

            for row in reader:

                if len(row) != expected_columns:
                    print("Skipping malformed row")
                    continue

                clean_row = []

                for value in row:    
                    clean_row.append(value.strip())
                
                writer.writerow(clean_row)
           
