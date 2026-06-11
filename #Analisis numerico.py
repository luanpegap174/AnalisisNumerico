#Analisis numerico

#Librerias
import random as rn
import math as mt

#Variables Globales
CantidadDeIncognitas:int = 40

def archivo(nombreDelArchivo:str) -> list[list[str]]: #esta funcion convierte la entrada en una matriz con todo los datos
    with open(nombreDelArchivo , "rt") as archivo:
        sistemaDeEcuaciones:str = archivo.read()
    sistemaDeEcuaciones:list =  sistemaDeEcuaciones.splitlines() 
    for i in range(0,len(sistemaDeEcuaciones),1):
        sistemaDeEcuaciones[i] = sistemaDeEcuaciones[i].split(";")
    return sistemaDeEcuaciones

def AXB(sistemaUnido:list[list[chr]])->tuple[list[float], list[str], list[float]]:
    axb:tuple[list[float],list[str],list[float]] = tuple(A:=list,X:=list,B:=list)
    
sistema = archivo("hola")
