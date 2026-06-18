#Analisis numerico

#Librerias
#from .DetectadoDeOrden import MatrizPonderadaDeEcuaciones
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

def AXB(sistemaUnido:list[list[str]]):#->tuple[list[float], list[str], list[float]]: #Separa de una matris global a un conjunto de 3 matrices A, X y B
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
        
def verificacionDeAlinealidadEntreEcuaciones(A:list)-> bool:# Revisa que la matris A sea cuadrada y su det != 0
    if len(A) != len(A[0]):
        return False
    if np.linalg.det(A) != 0:
        print("yes")
        return True
    else: 
        print("no")
        return False
    
def verificacionDeCriterioDeConvergencia(sistema:list)-> bool: #Reoredena las ecuaciones con el objetivo de que se obtenga la mayor precision
    convergeSeguro:bool = True # defino la variable
    for i in range(0,len(sistema)):
        if convergeSeguro != False:
            sum:int = 0
            for j in range(0,len(sistema[i])):
                if i!=j:sum += sistema[i][j]                
            if (abs(sistema[i][i]) >= sum): convergeSeguro=False
    return convergeSeguro    

def acomodoRapidoParaMejorarLaConvergencia(A:list[list],B:list)->list:
    #Empiezo definiendo las variables
    ecuacionesDisponibles:list[list] = A #Aca almaceno las que todavia no asigno
    ValoresAdjuntosDisponibles:list = B #Aca almaceno los valores de b sin asignar
    ecuacionesFinal:list[list] #Aca pongo A'
    ValoresFinales:list[list] #Aca pongo B'
    
    for i in range(0,len(A),1):
        
def iteracionGaussSeidel(A:list,X:list,B:list,ErrorDeseado = (10^-3), soluciones:list = True)->list:
    if soluciones: solucion = [0 for i in range(0,len(X))] #en caso de no conocer una solucion, inicializa todas en 0
    for i in range(0,len(X)):
        valor:int = 0
        for j in range(0,len(A[i])):
            if j!=i: valor -= (A[i][j] * soluciones[j])
        valor += B[j]
        valor = valor/valor[i][i]
        soluciones[i] = valor
    return soluciones
            
            
#sistema = archivo("Prueba - Hoja 1.csv")
#sistema = matriz = np.random.rand(40, 42)
#A,X,B = AXB(sistema)
#verificacionDeAlinealidadEntreEcuaciones(A)