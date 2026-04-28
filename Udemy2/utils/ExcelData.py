import openpyxl

def getRowCount(filename,sheetname):
    workbook = openpyxl.load_workbook(filename)
    sheet = workbook[sheetname]
    return sheet.max_row

def getColCount(filename,sheetname):
    workbook = openpyxl.load_workbook(filename)
    sheet = workbook[sheetname]
    return sheet.max_column

def getCellData(filename,sheetname, rownumber, columnnumber):
    workbook = openpyxl.load_workbook(filename)
    sheet = workbook[sheetname]
    return sheet.cell(row=rownumber, column=columnnumber).value

def setCellData(filename,sheetname, rownumber, columnnumber, inputnumber):
    workbook = openpyxl.load_workbook(filename)
    sheet = workbook[sheetname]
    sheet.cell(row=rownumber, column=columnnumber).value=inputnumber
    workbook.save("Book1.xlsx")

print(getRowCount("Book1.xlsx","Sheet1"))