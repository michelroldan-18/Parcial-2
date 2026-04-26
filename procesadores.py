#Archivo 1 =  en uno deben crear las clases 



#"""notas:
# Pandas es el corazón para el SIATA, 
# SciPy para abrir los archivos MAT, 
# NumPy para los cálculos estadísticos en 3D del EEG, 
# Matplotlib para toda la visualización.""""
import numpy as np
import pandas as pd
import scipy as sio
import matplotlib.pyplot as plt


#clase procesadorSiata (para los .csv)
#aqui se usaran los atributos dataframe de pandas
#metodos:
#"""
# cargar_datos()
# mostrar información()
# operaciones_columnas
# analisis_temporal()
# """
class procesadorSIATA:
    def __init__(self):
        self.datos = None
    def cargar_datos(self,t): 
        try: 
            self.datos = pd.read_csv(t)
            print(f"¡El archivo fue cargado con exito!")
            print(f"Dimensiones: {self.datos.shape[0]} filas, {self.datos.shape[1]} columnas\n")
        except FileNotFoundError:
            print("No se encontro el archivo, revisa la ruta")
    
    def mostrar_info(self):
        if self.datos is not None:
            print("Información")
            print(self.datos.info())
            print(self.datos.describe())
        else:
            print("Aun no hay datos cargados:(")

    def convertir_fecha(self,cf="fecha_hora"):
        if self.datos is not None:
            try:
                self.datos["fecha_hora"] = pd.to_datetime(self.datos[cf])
                self.datos.set_index("fecha_hora", inplace = True)
                print("Las fechas se convirtieron a indices")
                return True
            except Exception as E:
                print("Error para convertir fechas: {E}")
                return False
        else:
            print("Aun no hay datos cargados")

    def operaciones_columnas(self):
        #usar el set_index
        #plot, boxplot, histograma
        if self.datos is not None:
            #operación con apply
            self.datos["pm25_transformada"] = self.datos["pm10"].apply(lambda x: round(x, 2))  
            #operación con map
            self.datos["ozono"] = self.datos["ozono"].map(lambda y: "Alto" if y > 40 else "Bajo")
            #operacion suma de columnas
            self.datos["suma"] =self.datos["no"] + self.datos["no2"]
            print("operaciones listas")
            return True
        else:
            print("aun no se cargaron los datos")
            return False
    def graficar(self, columna):
        if self.datos is not None:
            fig, axes = plt.subplots(1, 3, figsize=(15,5))
            #Plot
            self.datos[columna].plot(ax=axes[0], title="plot")
            #boxplot
            self.datos[columna].plot( kind="box", ax=axes[1], title="boxplot")
            #histograma
            self.datos[columna].plot(kind="hist", ax=axes[2], title="Histograma")
            plt.savefig(f"grafico_{columna}.png")
            plt.show()
        
    def analisis(self):
        #hacer el resample
        pass


# Clase procesador EEG (para los .mat)
#  atributos de scipy
# Aqui es donde estan los estilo "diccionario"
# """
class procesadorEEG:
    def __init__(self):
        self.señal = None
        self.fs = 1000 # Frecuencia 1kHz
    def cargar_mat(self,r):
        try:
            info = sio.whosmat(r)
            print("variables encontradas en aarchivo .MAT")
            for v in info:
                print(f"Nombre: {v[0]}; Forma: {v[1]}" )
            diccionario = sio.loadmat(r)
            print("las llaves son: " + str(diccionario.keys()));
            self.señal = diccionario["data"]
            if self.señal.ndim == 3:
                self.señal =np.mean(self.señal, axis=2)
                print(f"La señal a sido cargada y convertida a 2D :{self.señal.shape}")
        except Exception as e:
            print(f"Error, no se pudo abrir el archivo {r}: {e}")
    def suma_y_grafica(self):
        if self.señal is None:
            print("Es necesario que cargue los datos")
            return
        
        c1 = int(input("Canal 1: "))
        c2 = int(input("Canal 2: "))
        c3 = int(input("Canal 3: "))
        tiempo_min = float(input("ingrese tiempo de inicio (segundos): "))
        tiempo_max = float(input("ingrese tiempo de final (segundos): "))
        #se convirtio el tiempo a indices de frecuencia (frecuencia = 1000 Hz))
        fs =1000
        id_min = int(tiempo_min * fs)
        id_max = int(tiempo_max * fs)
        
        #Operación de suma
        canales_sel = self.señal[[c1, c2, c3], id_min:id_max]
        suma_total = np.sum(canales_sel, axis=0)
        
        #vector de tiempo para el eje X
        tiempo = np.linspace (tiempo_min, tiempo_max, len(suma_total))
        #Graficar con subplots
        fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10, 8))
        
        # Subplot 1: Los 3 canales originales
        ax1.plot(tiempo, canales_sel[0], label=f"Canal {c1}")
        ax1.plot(tiempo, canales_sel[1], label=f"Canal {c2}")
        ax1.plot(tiempo, canales_sel[2], label=f"Canal {c3}")
        ax1.set_title("Canales Seleccionados")
        ax1.set_ylabel("Amplitud (uV)") # Unidad: Microvoltios
        ax1.legend()
        
        # Subplot 2: Resultado de la suma
        ax2.plot(tiempo, suma_total, color='red', label="Suma")
        ax2.set_title("Suma de canales")
        ax2.set_xlabel("Tiempo (s)")   # Unidad: Segundos
        ax2.set_ylabel("Amplitud (uV)")
        ax2.legend()
        
        plt.tight_layout()
        plt.savefig("resultado_EEG.png") 
        plt.show()
    
    
class sistema:
    def __init__(self):
        self.objeto = {}
    def guardar(self,nombre, x):
        self.objeto[nombre] = x
        print(f"'{nombre}' se almaceno")
    def buscar(self, nombre):
        if nombre in self.objeto:
            print(f"objeto'{nombre}' encontrado :)")
            return self.objeto[nombre]
        else:
            print(f"el objeto '{nombre}' no se encuentra")
            return None
    

