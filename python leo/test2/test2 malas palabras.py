from urllib import request
from urllib.error import URLError
lpo = ["coño", "bobo", "kangylon", "pinche", "tembo'i"]

def verificar_web(url):
    try:
        f = request.urlopen(url)
    except URLError:
        return('¡La url ' + ' no existe!')
    else:
        aux = f.read()
        contenido = aux.split()
        palabras_encontradas = []
        cantidad_po = 0
        for l in lpo:
            for con in contenido:
                if l in con.decode() :
                    palabras_encontradas.append(l)
                    
        return palabras_encontradas

url = 'https://paraguayologia.com/malas-palabras-los-100-insultos-y-sarcasmos-mas-usados-en-guarani-y-jopara/'
print("\n---------------------------------------\n")
print("\nInforme de sitio:")
print(verificar_web(url))