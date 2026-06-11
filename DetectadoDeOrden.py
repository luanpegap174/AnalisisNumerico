
def MatrizPonderadaDeEcuaciones(sistema:list)->list:
    matris:list = sistema
    for i in range(0,len(matris),1):
        matris.pop(len(matris[i]-1))
    
