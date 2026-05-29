import csv


with open('sample.csv','r') as csv_file:
    file_read = csv.reader(csv_file)

    with open('sample_csvwrite.csv','w') as write_file:
        write_file = csv.writer(write_file)

        for line in file_read:
            write_file.writerow(line)

# here the reader and writer return an object and we can perform differwnt methods by accessing the variable
#the output gives an list of all the rows in the csv file

with open('note.txt','w') as note:
    note.write("the output gives an list of all the rows in the csv file") 