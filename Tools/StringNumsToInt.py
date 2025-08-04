import re

# Diccionarios básicos
#KOREAN -*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*
korean_digits = {
    "영": 0, "공": 0,
    "일": 1, "이": 2, "삼": 3, "사": 4,
    "오": 5, "육": 6, "칠": 7, "팔": 8, "구": 9
}

korean_units = {
    "십": 10,
    "백": 100,
    "천": 1000
}

korean_big = {
    "만": 10_000,
    "억": 100_000_000,
    "조": 1_0000_0000_0000
}

#ENGLISH -*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*
ENGLISH_NUMS = {
    "zero": 0, "one": 1, "two": 2, "three": 3, "four": 4,
    "five": 5, "six": 6, "seven": 7, "eight": 8, "nine": 9,
    "ten": 10, "eleven": 11, "twelve": 12, "thirteen": 13, "fourteen": 14,
    "fifteen": 15, "sixteen": 16, "seventeen": 17, "eighteen": 18, "nineteen": 19,
    "twenty": 20, "thirty": 30, "forty": 40, "fifty": 50,
    "sixty": 60, "seventy": 70, "eighty": 80, "ninety": 90,
    "hundred": 100, "thousand": 1000
}

#SPANISH -*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*
SPANISH_NUMS = {
    # Unidades
    "cero": 0, "uno": 1, "una": 1, "dos": 2, "tres": 3, "cuatro": 4,
    "cinco": 5, "seis": 6, "siete": 7, "ocho": 8, "nueve": 9,
    "diez": 10, "once": 11, "doce": 12, "trece": 13, "catorce": 14,
    "quince": 15, "dieciséis": 16, "dieciseis": 16, "diecisiete": 17,
    "dieciocho": 18, "diecinueve": 19,

    # Decenas
    "veinte": 20, "treinta": 30, "cuarenta": 40, "cincuenta": 50,
    "sesenta": 60, "setenta": 70, "ochenta": 80, "noventa": 90,

    # Compuestos veinti-
    "veintiuno": 21, "veintidós": 22, "veintidos": 22, "veintitrés": 23, "veintitres": 23,
    "veinticuatro": 24, "veinticinco": 25, "veintiséis": 26, "veintiseis": 26,
    "veintisiete": 27, "veintiocho": 28, "veintinueve": 29,

    # Centenas
    "cien": 100, "ciento": 100, "doscientos": 200, "trescientos": 300,
    "cuatrocientos": 400, "quinientos": 500, "seiscientos": 600,
    "setecientos": 700, "ochocientos": 800, "novecientos": 900,

    # Miles
    "mil": 1000
}

#WORD TO NUMBER ENGLISH AND SPANISH -*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*
def words_to_number_Es_En(text: str, lang="en"):
    text = text.lower().strip()

    # limpiar "y" en español (ej. "treinta y cinco" -> "treinta cinco")
    if lang == "es":
        text = re.sub(r"\by\b", " ", text)

    # separar por espacios o guiones
    words = re.split(r"[\s\-]+", text)

    if lang == "en":
        numbers = ENGLISH_NUMS
        decimal_word = "point"
    else:
        numbers = SPANISH_NUMS
        decimal_word = "punto"   # México usa punto decimal

    total = 0
    current = 0
    decimal_part = ""
    in_decimal = False

    for word in words:
        if not word:  # ignorar cadenas vacías
            continue

        if word == decimal_word:
            in_decimal = True
            continue

        if in_decimal:
            if word in numbers:
                decimal_part += str(numbers[word])
            else:
                raise ValueError(f"Palabra desconocida en decimal: {word}")
            continue

        if word in numbers:
            val = numbers[word]
            if val == 100:
                if current == 0:
                    current = 1
                current *= 100
            elif val >= 1000:
                if current == 0:
                    current = 1
                total += current * val
                current = 0
            else:
                current += val
   #     else:
    #        raise ValueError(f"Palabra desconocida: {word}")

    total += current
    result = float(f"{total}.{decimal_part}") if decimal_part else total
    return result

#WORD TO NUMBER KOREAN -*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*
def words_to_number_Ko(text: str) -> int:
    total = 0
    current = 0
    num = 0

    for char in text:
        if char in korean_digits:
            num = korean_digits[char]
        elif char in korean_units:
            if num == 0:
                num = 1
            current += num * korean_units[char]
            num = 0
        elif char in korean_big:
            if num != 0:
                current += num
            if current == 0:
                current = 1
            total += current * korean_big[char]
            current = 0
            num = 0
        else:
            # carácter no numérico (ej: "원", "명") → lo ignoramos
            pass

    total += current + num
    return total