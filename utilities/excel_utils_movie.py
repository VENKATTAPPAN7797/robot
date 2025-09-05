import openpyxl

def get_row_count2(file,movie):
    workbook = openpyxl.load_workbook(file)
    sheet = workbook[movie]
    return (sheet.max_row)

def get_column_count2(file,movie):
    workbook = openpyxl.load_workbook(file)
    sheet = workbook[movie]
    return (sheet.max_column)

def read_data2(file,movie,row_num,column_num):
    workbook = openpyxl.load_workbook(file)
    sheet = workbook[movie]
    return (sheet.cell(row_num,column_num).value)

def write_data2(file,movie,row_num,column_num,data):
    workbook = openpyxl.load_workbook(file)
    sheet = workbook[movie]
    sheet.cell(row_num,column_num).value = data
    workbook.save(file)

def get_sheet_name2(path):
    return None