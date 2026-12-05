"""Calculadora de balance de potencia de un enlace de fibra óptica."""
import numpy as np
import matplotlib.pyplot as plt


def perdidas_totales(longitud_km, atenuacion_db_km, n_conectores=2,
                     perdida_conector_db=0.5, n_empalmes=0,
                     perdida_empalme_db=0.1):
    
    return (longitud_km * atenuacion_db_km
            + n_conectores * perdida_conector_db
            + n_empalmes * perdida_empalme_db)


def potencia_recibida(p_tx_dbm, longitud_km, atenuacion_db_km,
                      n_conectores=2, n_empalmes=0):
    
    return p_tx_dbm - perdidas_totales(longitud_km, atenuacion_db_km,
                                       n_conectores, n_empalmes=n_empalmes)


def margen(p_rx_dbm, sensibilidad_dbm):
    
    return p_rx_dbm - sensibilidad_dbm

def distancia_maxima(p_tx_dbm, sensibilidad_dbm, atenuacion_db_km,
                     n_conectores=2, perdida_conector_db=0.5,
                     n_empalmes=0, perdida_empalme_db=0.1,
                     margen_seguridad_db=0):
                       
    presupuesto = p_tx_dbm - sensibilidad_dbm - margen_seguridad_db
    perdidas_fijas = (n_conectores * perdida_conector_db
                      + n_empalmes * perdida_empalme_db)
    return (presupuesto - perdidas_fijas) / atenuacion_db_km

def dibujar_perfil(p_tx_dbm, longitud_km, atenuacion_db_km,
                   sensibilidad_dbm, archivo="grafica.png"):
    
    z = np.linspace(0, longitud_km, 200)
    p = p_tx_dbm - atenuacion_db_km * z
    plt.plot(z, p, label="Potencia en la fibra")
    plt.axhline(sensibilidad_dbm, color="red", linestyle="--",
                label="Sensibilidad del receptor")
    plt.xlabel("Distancia (km)")
    plt.ylabel("Potencia (dBm)")
    plt.title("Evolución de la potencia en el enlace")
    plt.legend()
    plt.grid(True)
    plt.savefig(archivo, dpi=150)
    plt.close()


if __name__ == "__main__":
    P_TX = 0          # dBm
    LONGITUD = 80     # km
    ALFA = 0.2        # dB/km
    SENSIBILIDAD = -28  # dBm

    p_rx = potencia_recibida(P_TX, LONGITUD, ALFA, n_conectores=2, n_empalmes=3)
    print(f"Potencia recibida: {p_rx:.2f} dBm")
    print(f"Margen: {margen(p_rx, SENSIBILIDAD):.2f} dB")
    dibujar_perfil(P_TX, LONGITUD, ALFA, SENSIBILIDAD)
