#Analisis numerico

#Librerias
from .DetectadoDeOrden import MatrizPonderadaDeEcuaciones
import numpy as np

#Variables Globales
CantidadDeIncognitas:int = 40

def archivo(nombreDelArchivo:str) -> list[list[str]]: #esta funcion convierte la entrada en una matriz con todo los datos
    with open(nombreDelArchivo , "rt") as archivo:
        sistemaDeEcuaciones:str = archivo.read()
    sistemaDeEcuaciones:list =  sistemaDeEcuaciones.splitlines() 
    for i in range(0,len(sistemaDeEcuaciones),1):
        sistemaDeEcuaciones[i] = sistemaDeEcuaciones[i].split(",")
    return sistemaDeEcuaciones

def AXB(sistemaUnido:list[list[str]]):#->tuple[list[float], list[str], list[float]]:
    axb:tuple[list[float],list[str],list[float]] = tuple([A:=list(),X:=list(),B:=list()])
    for n in range(0,len(sistemaUnido),1):
        A.append(list())
        for i in range(0,len(sistemaUnido[0])-2,1):
            A[n].append(float(sistemaUnido[n][i]))
        for i in range(len(sistemaUnido)-2,len(sistemaUnido)-1,1):
            X.append(sistemaUnido[len(sistemaUnido)-1][len(sistemaUnido[i])-2])
        for i in range(len(sistemaUnido)-2,len(sistemaUnido)-1,1):
            B.append(float(sistemaUnido[len(sistemaUnido)-1][len(sistemaUnido[i])-1]))
    return axb
        
def verificacionDeAlinealidadEntreEcuaciones(A:list)-> bool:
    if len(A) != len(A[0]):
        return False
    if np.linalg.det(A) != 0:
        print("yes")
        return True
    else: 
        print("no")
        return False
    
def ordenadoDeEcuaciones(sistema:list)-> list:
    ecuacionesOriginales:list = sistema
    ecuacionesLibres:list = sistema
    NuevoSistema:list = []
    
    
sistema = archivo("Prueba - Hoja 1.csv")
#sistema = matriz = np.random.rand(40, 42)
#A,X,B = AXB(sistema)
#verificacionDeAlinealidadEntreEcuaciones(A)
MatrizPonderadaDeEcuaciones(sistema)