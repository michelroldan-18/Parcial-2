from procesadores import *
import scipy.io as sio
import pandas as pd
import os

def main():
    sis = sistema()
    while True:
        menu = int(input("\n\t -----MENÚ-----\n1.Cargar SIATA (.csv)\n2.Cargar EEG(.mat)\n3.Buscar objeto\n4.Salir"))
        if menu == "1":
            ruta = input(" Escriba la  ruta del archivo CSV: ")
            obj = procesadorSIATA()
            obj.cargar_datos(ruta)
            nombre = input("Escriba el nombre del objeto: ")
            sis.guardar(nombre, obj)
        elif menu == "2":
            pass
        elif menu == "3":
            pass
        elif menu == "4":
            break
        else:
            print("opción no valida intente nuevamente")

if __name__ == "__main__":
    main()