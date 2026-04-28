import openpyxl

workbook = openpyxl.load_workbook('Book1.xlsx')
sheet = workbook["Sheet3"]
# sheet.cell(row=1,column=3).value="qatest3"
#
# workbook.save('Book1.xlsx')

for rows in range(1, 6):
    for cols in range(1, 6):
        sheet.cell(row=rows, column=cols).value = "qatest3"

workbook.save("Book1.xlsx")