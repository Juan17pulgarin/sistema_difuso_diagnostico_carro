import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl
import tkinter as tk
from tkinter import ttk, messagebox
import matplotlib.pyplot as plt

sonidos = ctrl.Antecedent(np.arange(0, 11, 1), 'sonidos')
pintura = ctrl.Antecedent(np.arange(0, 11, 1), 'pintura')
esfuerzo = ctrl.Antecedent(np.arange(0, 11, 1), 'esfuerzo')
estado = ctrl.Consequent(np.arange(0, 101, 1), 'estado')

sonidos['bajo'] = fuzz.trimf(sonidos.universe, [0, 0, 4])
sonidos['medio'] = fuzz.trimf(sonidos.universe, [2, 5, 8])
sonidos['alto'] = fuzz.trimf(sonidos.universe, [6, 10, 10])

pintura['mala'] = fuzz.trimf(pintura.universe, [0, 0, 4])
pintura['regular'] = fuzz.trimf(pintura.universe, [2, 5, 8])
pintura['buena'] = fuzz.trimf(pintura.universe, [6, 10, 10])

esfuerzo['bajo'] = fuzz.trimf(esfuerzo.universe, [0, 0, 4])
esfuerzo['medio'] = fuzz.trimf(esfuerzo.universe, [2, 5, 8])
esfuerzo['alto'] = fuzz.trimf(esfuerzo.universe, [6, 10, 10])

estado['malo'] = fuzz.trimf(estado.universe, [0, 0, 35])
estado['regular'] = fuzz.trimf(estado.universe, [35, 55, 75])
estado['bueno'] = fuzz.trimf(estado.universe, [70, 100, 100])
estado.defuzzify_method = 'centroid'

reglas = [
    ctrl.Rule(sonidos['bajo'] & pintura['mala'] & esfuerzo['bajo'], estado['regular']),
    ctrl.Rule(sonidos['bajo'] & pintura['mala'] & esfuerzo['medio'], estado['regular']),
    ctrl.Rule(sonidos['bajo'] & pintura['mala'] & esfuerzo['alto'], estado['malo']),

    ctrl.Rule(sonidos['bajo'] & pintura['regular'] & esfuerzo['bajo'], estado['bueno']),
    ctrl.Rule(sonidos['bajo'] & pintura['regular'] & esfuerzo['medio'], estado['regular']),
    ctrl.Rule(sonidos['bajo'] & pintura['regular'] & esfuerzo['alto'], estado['malo']),

    ctrl.Rule(sonidos['bajo'] & pintura['buena'] & esfuerzo['bajo'], estado['bueno']),
    ctrl.Rule(sonidos['bajo'] & pintura['buena'] & esfuerzo['medio'], estado['bueno']),
    ctrl.Rule(sonidos['bajo'] & pintura['buena'] & esfuerzo['alto'], estado['regular']),

    ctrl.Rule(sonidos['medio'] & pintura['mala'] & esfuerzo['bajo'], estado['regular']),
    ctrl.Rule(sonidos['medio'] & pintura['mala'] & esfuerzo['medio'], estado['malo']),
    ctrl.Rule(sonidos['medio'] & pintura['mala'] & esfuerzo['alto'], estado['malo']),

    ctrl.Rule(sonidos['medio'] & pintura['regular'] & esfuerzo['bajo'], estado['regular']),
    ctrl.Rule(sonidos['medio'] & pintura['regular'] & esfuerzo['medio'], estado['regular']),
    ctrl.Rule(sonidos['medio'] & pintura['regular'] & esfuerzo['alto'], estado['malo']),

    ctrl.Rule(sonidos['medio'] & pintura['buena'] & esfuerzo['bajo'], estado['bueno']),
    ctrl.Rule(sonidos['medio'] & pintura['buena'] & esfuerzo['medio'], estado['regular']),
    ctrl.Rule(sonidos['medio'] & pintura['buena'] & esfuerzo['alto'], estado['regular']),

    ctrl.Rule(sonidos['alto'] & pintura['mala'] & esfuerzo['bajo'], estado['malo']),
    ctrl.Rule(sonidos['alto'] & pintura['mala'] & esfuerzo['medio'], estado['malo']),
    ctrl.Rule(sonidos['alto'] & pintura['mala'] & esfuerzo['alto'], estado['malo']),

    ctrl.Rule(sonidos['alto'] & pintura['regular'] & esfuerzo['bajo'], estado['malo']),
    ctrl.Rule(sonidos['alto'] & pintura['regular'] & esfuerzo['medio'], estado['malo']),
    ctrl.Rule(sonidos['alto'] & pintura['regular'] & esfuerzo['alto'], estado['malo']),

    ctrl.Rule(sonidos['alto'] & pintura['buena'] & esfuerzo['bajo'], estado['regular']),
    ctrl.Rule(sonidos['alto'] & pintura['buena'] & esfuerzo['medio'], estado['malo']),
    ctrl.Rule(sonidos['alto'] & pintura['buena'] & esfuerzo['alto'], estado['malo'])
]

sistema_ctrl = ctrl.ControlSystem(reglas)
sistema = ctrl.ControlSystemSimulation(sistema_ctrl)

def calcular_estado():
    try:
        s = float(entry_sonidos.get())
        p = float(entry_pintura.get())
        e = float(entry_esfuerzo.get())
        if not (0 <= s <= 10 and 0 <= p <= 10 and 0 <= e <= 10):
            messagebox.showwarning("Entrada inválida", "Los valores deben estar entre 0 y 10.")
            return
        sistema.input['sonidos'] = s
        sistema.input['pintura'] = p
        sistema.input['esfuerzo'] = e
        sistema.compute()
        v = sistema.output['estado']
        etiqueta_resultado.config(text=f"Estado del carro: {v:.2f}%")
        if v < 40:
            etiqueta_mensaje.config(text="🚨 MAL", foreground="#c0392b")
        elif v < 70:
            etiqueta_mensaje.config(text="⚠️ REGULAR", foreground="#e67e22")
        else:
            etiqueta_mensaje.config(text="✅ BUENO", foreground="#27ae60")
        estado.view(sim=sistema)
        plt.show()
    except ValueError:
        messagebox.showerror("Error", "Ingrese números de 0 a 10.")
    except Exception as ex:
        messagebox.showerror("Error del sistema", str(ex))

ventana = tk.Tk()
ventana.title("Sistema Experto: Diagnóstico de Auto")
ventana.geometry("500x400")
ventana.resizable(False, False)

style = ttk.Style()
style.theme_use('clam')
BG = "#f4f4f9"; FG = "#2c3e50"; PRI = "#00796b"
ventana.configure(bg=BG)
style.configure("TFrame", background=BG)
style.configure("TLabel", background=BG, foreground=FG, font=("Helvetica", 11))
style.configure("TButton", font=("Helvetica", 12, "bold"))

main_frame = ttk.Frame(ventana, padding="25 25 25 25")
main_frame.pack(fill=tk.BOTH, expand=True)

ttk.Label(main_frame, text="Diagnóstico Inteligente del Automóvil", font=("Helvetica", 16, "bold"), foreground=PRI).grid(row=0, column=0, columnspan=2, pady=(0, 20))
ttk.Label(main_frame, text="Nivel de Sonidos (0-10):").grid(row=1, column=0, sticky="e", pady=5)
entry_sonidos = ttk.Entry(main_frame, width=15); entry_sonidos.insert(0, "1"); entry_sonidos.grid(row=1, column=1, pady=5)
ttk.Label(main_frame, text="Estado de la Pintura (0-10):").grid(row=2, column=0, sticky="e", pady=5)
entry_pintura = ttk.Entry(main_frame, width=15); entry_pintura.insert(0, "9"); entry_pintura.grid(row=2, column=1, pady=5)
ttk.Label(main_frame, text="Nivel de Esfuerzo (0-10):").grid(row=3, column=0, sticky="e", pady=5)
entry_esfuerzo = ttk.Entry(main_frame, width=15); entry_esfuerzo.insert(0, "1"); entry_esfuerzo.grid(row=3, column=1, pady=5)

ttk.Separator(main_frame, orient='horizontal').grid(row=4, column=0, columnspan=2, sticky="ew", pady=15)
ttk.Button(main_frame, text="Diagnosticar Estado del Carro", command=calcular_estado).grid(row=5, column=0, columnspan=2, pady=20)

etiqueta_resultado = ttk.Label(main_frame, text="Estado del carro: --", font=("Helvetica", 14, "bold"), foreground=FG); etiqueta_resultado.grid(row=6, column=0, columnspan=2, pady=5)
etiqueta_mensaje = ttk.Label(main_frame, text="", font=("Helvetica", 16, "bold")); etiqueta_mensaje.grid(row=7, column=0, columnspan=2, pady=10)

ventana.mainloop()
