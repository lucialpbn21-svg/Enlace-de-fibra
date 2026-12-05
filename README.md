# Enlace de fibra 
Calculadora en Python del balance de potencia de un enlace de fibra óptica.

## ¿Qué hace?
Calcula la potencia que llega al receptor y el margen sobre su sensibilidad, teniendo en cuenta la atenuación de la fibra, los conectores y los empalmes. También dibuja la evolución de la potencia a lo largo del enlace.
Calcula la distancia máxima del enlace para un margen dado.

## Para ejecutarlo 
    pip install numpy matplotlib pytest 
    python enlace.py
    pytest

## Ejemplo
Enlace de 80 km, 0,2 dB/km, 2 conectores y 3 empalmes.
Potencia recibida: -17,30 dBm
Margen: 10,7 dB

![Gráfica](grafica.png)

## Tecnologias
Python, NumPy, Matplotlib, pytest

## Autora
Lucia Lopez Benitez 
