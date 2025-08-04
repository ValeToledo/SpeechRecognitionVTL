AssitantName = ["MONICA", "MÓNICA"]
Es_ActivateCommand = ["HOLA", "HEY", "DESPIERTA"]
DeactivateCommands = ["BYE", "SEE YOU", "ADIÓS", "NOS VEMOS"]

def ActiveCommand(TextRecog: str) -> bool:
    flag = False
    try:
        textArray = TextRecog.split(" ")
        Sizetext = len(textArray)

        if Sizetext == 2:
            if any(palabra in TextRecog.upper() for palabra in AssitantName):
                if any(palabra in TextRecog.upper() for palabra in Es_ActivateCommand):
                    flag = True
    except Exception as e:
        print(f"Error en ActiveCommand + {e}")
    return flag

def IsDeactiveCommand(TextRecog: str) -> bool:
    flag = False
    try:
        textArray = TextRecog.split(" ")
        Sizetext = len(textArray)
        counter = 0
        for palabra in DeactivateCommands:
            if palabra in TextRecog.upper():
                counter = counter + 1
                if counter == Sizetext:
                    flag = True
    except Exception as e:
        print(f"Error en IsDeactiveCommand {e}")
    return flag

def FormatString(Texto: str) -> str:
    result = Texto
    try:     
        result = result.replace("\"text\" : \"", "")
        result = result.replace("\"", "")
        result = result.replace("{", "")
        result = result.replace("}", "")
        result = result.replace("\n", "")
    except:
        print("Error en FromatString") 
    return result