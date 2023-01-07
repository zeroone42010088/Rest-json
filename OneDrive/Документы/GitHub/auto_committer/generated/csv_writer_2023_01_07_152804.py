import csv
rows = [['Name','Score'], ['Alice',95], ['Bob',88]]
with open('scores.csv','w',newline='',encoding='utf-8') as f:
    csv.writer(f).writerows(rows)
print('Wrote scores.csv')
