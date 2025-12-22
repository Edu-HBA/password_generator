import string
import secrets

LENGTH_LIMITS = (8, 32)

UPPERCASE_CHARS = list(string.ascii_uppercase)
LOWERCASE_CHARS = list(string.ascii_lowercase)
DIGIT_CHARS = list(string.digits)
SPECIAL_CHARS = list(string.punctuation)

def validate_length(length):
    return LENGTH_LIMITS[0] <= length <= LENGTH_LIMITS[1]


def validate_preferences(preferences):
    for key, value in preferences.items():
        if value == True:
            return True
    
    return False


def build_char_list(preferences):
    char_list = []
    
    if preferences.get("mayusculas"):
        char_list.extend(UPPERCASE_CHARS)

    if preferences.get("minusculas"):
        char_list.extend(LOWERCASE_CHARS)
    
    if preferences.get("numeros"):
        char_list.extend(DIGIT_CHARS)
    
    if preferences.get("especiales"):
        char_list.extend(SPECIAL_CHARS)
    
    return char_list


def generate_password(length, char_list):
    password = ""
    
    for i in range(length):
        random_char = secrets.choice(char_list)
        password = password + random_char
    
    return password
