import openpyxl

def get_row_count1(file,category):
    workbook = openpyxl.load_workbook(file)
    sheet = workbook[category]
    return (sheet.max_row)

def get_column_count1(file,category):
    workbook = openpyxl.load_workbook(file)
    sheet = workbook[category]
    return (sheet.max_column)

def read_data1(file,category,row_num,column_num):
    workbook = openpyxl.load_workbook(file)
    sheet = workbook[category]
    return (sheet.cell(row_num,column_num).value)

def write_data1(file,category,row_num,column_num,data):
    workbook = openpyxl.load_workbook(file)
    sheet = workbook[category]
    sheet.cell(row_num,column_num).value = data
    workbook.save(file)

def get_sheet_name1(path):
    return None