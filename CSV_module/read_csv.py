import csv



with open('sample.csv','r') as csv_file:
    file_read = csv.reader(csv_file)

    for line in file_read:
        print(line)

    # this gives output like a list for all the rows, here line = each rows from the csv file


with open('sample.csv','r') as csv_file:
    file_read = csv.reader(csv_file)

    with open('sample_csvwrite.csv','w') as write_file:
        write_file = csv.writer(write_file)

        for line in file_read:
            write_file.writerow(line)