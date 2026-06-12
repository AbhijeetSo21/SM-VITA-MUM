import mysql.connector as m
mydatabase=m.connect(host="localhost",user="root",password="AbHiJeEt@1234",database="pythondb1")

def getDatabase_Cursor():
    cursor = mydatabase.cursor()
    return mydatabase, cursor
