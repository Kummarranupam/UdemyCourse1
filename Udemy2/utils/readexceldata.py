import openpyxl

workbook = openpyxl.load_workbook('Book1.xlsx')

sheet = workbook["Sheet1"]
rows = sheet.max_row
cols = sheet.max_column

for row in range(1, rows+1):
    for col in range(1, cols+1):
        print(sheet.cell(row=rows, column=col).value, end=" ")


