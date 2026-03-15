"""
Gestor de Tareas Completo
Agregar | Mostrar | Eliminar Individual | Limpiar Todo
"""

import tkinter as tk
from tkinter import messagebox

# Lista de tareas
tareas = []

# Ventana principal
ventana = tk.Tk()
ventana.title("Gestor de Tareas")
ventana.geometry("600x500")
ventana.resizable(True, True)

# Título
titulo = tk.Label(
    ventana,
    text="📝 GESTOR DE TAREAS",
    font=("Arial", 18, "bold"),
    bg="#4CAF50",
    fg="white",
    pady=10
)
titulo.pack(fill=tk.X)

# Frame entrada
frame_entrada = tk.Frame(ventana, pady=20)
frame_entrada.pack(fill=tk.X, padx=20)

tk.Label(frame_entrada, text="Nueva tarea:", font=("Arial", 12)).pack(side=tk.LEFT)
entrada_tarea = tk.Entry(frame_entrada, width=40, font=("Arial", 12))
entrada_tarea.pack(side=tk.LEFT, padx=10, fill=tk.X, expand=True)
entrada_tarea.focus()


def agregar_tarea():
    """Agrega nueva tarea"""
    tarea = entrada_tarea.get().strip()

    if not tarea:
        messagebox.showwarning("Advertencia", "¡Escribe una tarea!")
        entrada_tarea.focus()
        return

    tareas.append(tarea)
    entrada_tarea.delete(0, tk.END)
    mostrar_tareas()
    entrada_tarea.focus()


btn_agregar = tk.Button(
    frame_entrada,
    text="➕ AGREGAR",
    command=agregar_tarea,
    bg="#2196F3",
    fg="white",
    font=("Arial", 11, "bold"),
    padx=20
)
btn_agregar.pack(side=tk.RIGHT)

# Frame lista con scrollbar
lista_frame = tk.Frame(ventana)
lista_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=(0, 20))

tk.Label(lista_frame, text="Lista de tareas:", font=("Arial", 11, "bold")).pack(anchor=tk.W)

# Listbox principal
lista_tareas = tk.Listbox(
    lista_frame,
    font=("Arial", 11),
    height=12,
    selectmode=tk.SINGLE
)
lista_tareas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, pady=(5, 0))

# Scrollbar
scrollbar = tk.Scrollbar(lista_frame)
scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
lista_tareas.config(yscrollcommand=scrollbar.set)
scrollbar.config(command=lista_tareas.yview)


def mostrar_tareas():
    """Actualiza lista visual"""
    lista_tareas.delete(0, tk.END)
    for i, tarea in enumerate(tareas, 1):
        lista_tareas.insert(tk.END, f"{i:2d}. {tarea}")


def eliminar_seleccionada():
    """Elimina tarea seleccionada"""
    seleccion = lista_tareas.curselection()

    if not seleccion:
        messagebox.showwarning("Advertencia", "Selecciona una tarea")
        return

    indice = seleccion[0]  # Primer elemento seleccionado

    if messagebox.askyesno("Confirmar", f"¿Eliminar tarea {indice + 1}?"):
        del tareas[indice]
        mostrar_tareas()


def limpiar_todo():
    """Limpia todas las tareas"""
    if not tareas:
        messagebox.showinfo("Información", "No hay tareas")
        return

    if messagebox.askyesno("Confirmar", "¿Eliminar TODAS las tareas?"):
        tareas.clear()
        mostrar_tareas()


# Frame botones acción
frame_botones = tk.Frame(ventana)
frame_botones.pack(pady=15)

# Botón Eliminar Seleccionada
btn_eliminar = tk.Button(
    frame_botones,
    text="❌ ELIMINAR SELECCIONADA",
    command=eliminar_seleccionada,
    bg="#FF9800",
    fg="white",
    font=("Arial", 11, "bold"),
    padx=20,
    pady=8,
    state=tk.DISABLED  # Deshabilitado hasta seleccionar
)
btn_eliminar.pack(side=tk.LEFT, padx=10)

# Botón Limpiar Todo
btn_limpiar = tk.Button(
    frame_botones,
    text="🗑️ LIMPIAR TODO",
    command=limpiar_todo,
    bg="#F44336",
    fg="white",
    font=("Arial", 11, "bold"),
    padx=20,
    pady=8
)
btn_limpiar.pack(side=tk.LEFT, padx=10)


# Evento selección (habilita botón eliminar)
def on_seleccion(event=None):
    """Habilita/desabilita botón eliminar"""
    if lista_tareas.curselection():
        btn_eliminar.config(state=tk.NORMAL)
    else:
        btn_eliminar.config(state=tk.DISABLED)


lista_tareas.bind("<<ListboxSelect>>", on_seleccion)


# Atajos teclado
def agregar_con_enter(event=None):
    agregar_tarea()


def eliminar_con_delete(event=None):
    eliminar_seleccionada()


def limpiar_con_ctrl_l(event=None):
    limpiar_todo()


ventana.bind("<Return>", agregar_con_enter)
ventana.bind("<Delete>", eliminar_con_delete)
ventana.bind("<Control-L>", limpiar_con_ctrl_l)

# Iniciar
if __name__ == "__main__":
    ventana.mainloop()