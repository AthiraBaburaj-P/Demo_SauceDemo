import openpyxl

def get_data():
    workbook = openpyxl.load_workbook("C://Users//athul//PycharmProjects//M23PythonSelenium//PART_C//Demo_Saucedemo_Framework//test_data//login_data.xlsx")
    worksheet = workbook['Login_data']


    data =[]

    for row in worksheet.iter_rows(min_row=2,values_only=True):
        data.append(row)

    return data


