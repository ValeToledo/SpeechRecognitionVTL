import pyodbc
import pandas as pd

conexion = pyodbc.connect

def ConString() -> str:
    server = '<LOCALHOST>'
    bd = '<SVMET_STEELMAKING_PROCESS_DATABASE>'
    username = '<sa>'
    Password = '<SVMET1004HEX>'
    driver = '{ODBC Driver 17 for SQL Server}'
    result = 'DRIVER=' + driver + ';SERVER=tcp:' + server + ';' + 'DATABASE=' + bd + ';UID=' + username + ';PWD=' + Password
    return result

def ConString2() -> str:
    server = 'LOCALHOST'
    bd = 'SVMET_STEELMAKING_PROCESS_DATABASE'
    username = 'sa'
    Password = 'SVMET1004HEX'
    driver = '{ODBC Driver 17 for SQL Server}'
    result = 'DRIVER=' + driver + ';SERVER=tcp:' + server + ';' + 'DATABASE=' + bd + ';UID=' + username + ';PWD=' + Password
    return result

def GetTable(tableName: str) -> object:
    try:
        constr = ConString2()
        conn = pyodbc.connect(constr)
        if conn:
            df = pd.read_sql("SELECT * FROM " + tableName, conn)        
        conn.close()
        TableResult = df.head
        return TableResult
    except Exception as e:
        print(f"Error en GetTable -> {e}")
        conn = None