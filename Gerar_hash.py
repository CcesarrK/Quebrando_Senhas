import hashlib 
import base64

def gerar_hash(texto):
    
    texto_bytes = texto.encode('utf-8') #define "texto_bytes" com as informações do texto, transformadas em bytes

    cha = hashlib.sha512(texto_bytes).digest() #define "chá" com as informações do "texto_bytes" transformadas em hash da biblioteca 'sha512'

    hash_base64 = base64.b64encode(cha).decode('utf-8') #define "hash_base64" com as informações do "chá" decodificada em Base64

    return hash_base64 #retorna toda a informação do "hash_base64"
