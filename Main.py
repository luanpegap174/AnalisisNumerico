#Analisis numerico

#Librerias
#from .DetectadoDeOrden import MatrizPonderadaDeEcuaciones
import numpy as np

#Variables Globales
CantidadDeIncognitas:int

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

        X.append(sistemaUnido[n][len(sistemaUnido[0])-2])        
        B.append(float(sistemaUnido[n][len(sistemaUnido[0])-1]))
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
        None
        
def iteracionGaussSeidel(A:list,X:list,B:list,ErrorDeseado = (10^-3), soluciones:list = True)->list:
    if soluciones == True:
        soluciones = [0 for i in range(0,len(X))] #en caso de no conocer una solucion, inicializa todas en 0
    for i in range(0,len(X)):
        valor:float = 0
        for j in range(0,len(A[i])):
            if j!=i: valor -= (A[i][j] * soluciones[j])
        valor += B[i]
        valor = valor/A[i][i]
        soluciones[i] = valor
    return soluciones
            
            
sistema = archivo("Prueba - Hoja 1.csv")
A,X,B = AXB(sistema)
sol = iteracionGaussSeidel(A=A,X=X,B=B, ErrorDeseado= 0)
print(sol)
for a in range(5):
    sol = iteracionGaussSeidel(A=A,X=X,B=B, ErrorDeseado= 0, soluciones=sol)
    print(sol)