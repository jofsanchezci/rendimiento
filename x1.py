#Medir del rendimiento de una máquina
#Factorial n!=n*(n-2)*(n-2)*....*1
#Eje: 5!=5*4*3*2*1
# 0!=1 1!=1
# si n<0 n! No esta definido
import time
import matplotlib.pyplot as plt
lista_tiempo_i=[]
lista_tiempo_r=[]

def facto_i(n):
	if n<0:
		return 'ERROR'
	elif n==0 or n==1:
		return 1
	else:
		cont=1
		for i in range(1,n+1):
			cont*=i
	return cont

def facto_r(n):
	if n<0:
		return 'ERROR'
	elif n==1 or n==0:
		return 1
	else:
		return n*facto_r(n-1)


for i in range(1000):
	inicio=time.time()
	resul=facto_i(i)
	fin=time.time()
	tiempo=fin-inicio
	ini=time.time()
	resul2=facto_r(i)
	fin2=time.time()
	tiempo2=fin2-ini
	lista_tiempo_i.append(tiempo)
	lista_tiempo_r.append(tiempo2)

#x=int(input())
print(lista_tiempo_i)
print(lista_tiempo_r)
plt.plot(lista_tiempo_i, label='Iterativo')
plt.plot(lista_tiempo_r, label='Recursivo')
plt.legend()
plt.xlabel('Numeros')
plt.ylabel('Tiempos Seg')
plt.title('Comparación de tiempos entre Iterativo vs Recursivo')
plt.grid()
plt.show()


