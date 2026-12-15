# Arthur
%%writefile house_points_report.py
# Focus problem 2
#
# Read a CSV file containing student,house,points records.
# Create one output file for each house and a summary.txt file.
# Return a dictionary containing the total points for each house.

from pathlib import Path
import csv
import shutil


def house_points(input_file='house_points.csv', output_dir='House_Point_Reports'):
    output_path = Path(output_dir)
    if output_path.exists():
        shutil.rmtree(output_path)
    output_path.mkdir(parents=True, exist_ok=True)

    with (
        open(input_file, 'r', newline='') as inputcsv,
        open(output_path / 'Red.txt', 'w') as f1,
        open(output_path / 'Blue.txt', 'w') as f2,
        open(output_path / 'Green.txt', 'w') as f3,
        open(output_path / 'Gold.txt', 'w') as f4,
        open(output_path / 'summary.txt', 'w') as summ
    ):

        result = {
              'Red':[0, f1],
              'Blue':[0, f2], 
              'Green':[0, f3],
              'Gold':[0, f4]
              }
        reader = csv.reader(inputcsv)

        next(reader)

        for line in reader:
            result[line[1]][0] += int(line[2])
            result[line[1]][1].write(f'{line[0]}: {line[2]}\n')
        for key, value in result.items():
            summ.write(f'{key}: {value[0]}\n')
        max_key = max(result, key=lambda x: result[x][0])
        winners = []
        for key, value in result.items():
            if value[0] == result[max_key][0]:
                winners.append(key)
            summ.write(f'{key}: {value[0]}\n')
        summ.write(f'winner: {' and '.join(winners)}')
