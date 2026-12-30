import csv
from pathlib import Path


# Find the feilds

# For reading a file so would use for scikit-lear i think
# with open('file_name.cvs', 'r') as csv_file:
#     csv_reader = csv.reader(csv_file)

#     for line in csv_reader:
#         print(line[2])

# For writing to a file

fieldnames = ['letter', 'coords']

rows = [
    {'letter': 'a', 'coords': 95}
]


with open('asl_data.csv', 'a', newline="") as csv_file:
    csv_writer = csv.DictWriter(csv_file, fieldnames=fieldnames)
    csv_writer.writeheader()
    csv_writer.writerow(rows)


# Create feildnames
# Create the hand cords
# then see if you click an a-c
# collect hand cords into the csv file

CSV_PATH = DATA_DIR / "asl_data.csv"

key = ""



with open(CSV_PATH, 'w', newline="") as csv_file:
    if key == ord('a'):
        csv_writer = csv.writer(csv_file)
        csv_writer.writerow(key)


