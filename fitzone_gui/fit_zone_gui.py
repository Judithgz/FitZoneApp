import tkinter as tk
from tkinter import ttk
from tkinter.messagebox import showerror, showinfo
from fitzone_gui.cliente import Cliente
from fitzone_gui.cliente_dao import ClienteDAO


class App(tk.Tk):
    WINDOW_COLOR = '#9C2007'

    def __init__(self):
        super().__init__()
        self.id_cliente = None
        self.window_configure()
        self.grid_configure()
        self.show_title()
        self.show_format()
        self.show_table()
        self.show_buttons()

    def window_configure(self):
        self.geometry('700x500')
        self.title('FitZone App')
        self.configure(background=App.WINDOW_COLOR)
        #Styles
        self.styles = ttk.Style()
        self.styles.theme_use('clam') #Dark mode
        self.styles.configure(self, background=App.WINDOW_COLOR, foreground='black', fieldbackground='#FCC6BB')

    def grid_configure(self):
        self.columnconfigure(0, weight=1)
        self.columnconfigure(1, weight=1)

    def show_title(self):
        label_title = ttk.Label(self, text='FitZone GYM', font=('Arial', 20), background=App.WINDOW_COLOR, foreground='white')
        label_title.grid(row=0, column=0, columnspan=2, pady=30)

    def show_format(self):
        self.frame_form = ttk.Frame()
        # Nombre
        label_nombre = ttk.Label(self.frame_form, text="Nombre: ")
        label_nombre.grid(row=0, column=0, sticky=tk.W, pady=30, padx=5)
        self.nombre_txt = ttk.Entry(self.frame_form)
        self.nombre_txt.grid(row=0, column =1)
        # Apellido
        label_apellido = ttk.Label(self.frame_form, text="Apellido: ")
        label_apellido.grid(row=1, column=0, sticky=tk.W, pady=30, padx=5)
        self.apellido_txt = ttk.Entry(self.frame_form)
        self.apellido_txt.grid(row=1, column=1)
        # Membresia
        label_membresia = ttk.Label(self.frame_form, text="Membresia: ")
        label_membresia.grid(row=2, column=0, sticky=tk.W, pady=30, padx=5)
        self.membresia_txt = ttk.Entry(self.frame_form)
        self.membresia_txt.grid(row=2, column=1)

        # Frame Form position
        self.frame_form.grid(row=1, column=0)

    def show_table(self):
        self.frame_table = ttk.Frame(self)
        self.styles.configure('TreeView', background='#FCC6BB', foreground='black',
                              fieldbackground='#FCC6BB', rowheight=20)
        columnas = ('Id', 'Nombre', 'Apellido', 'Membresia')
        self.tabla = ttk.Treeview(self.frame_table, columns=columnas, show='headings')
        self.tabla.grid(row=0, column=0)
        self.frame_table.grid(row=1, column=1, padx=20)

        # Headings
        self.tabla.heading('Id', text='Id', anchor=tk.CENTER)
        self.tabla.heading('Nombre', text='Nombre', anchor=tk.W)
        self.tabla.heading('Apellido', text='Apellido', anchor=tk.W)
        self.tabla.heading('Membresia', text='Membresia', anchor=tk.W)

        self.tabla.column('Id', anchor=tk.CENTER, width=50)
        self.tabla.column('Nombre', anchor=tk.W, width=100)
        self.tabla.column('Apellido', anchor=tk.W, width=100)
        self.tabla.column('Membresia', anchor=tk.W, width=100)

        # Database Conection
        clientes = ClienteDAO.seleccionar()
        for cliente in clientes:
            self.tabla.insert(parent='', index=tk.END, values=(cliente.id, cliente.nombre, cliente.apellido, cliente.membresia))


        # Adding Scrollbar
        scrollbar = ttk.Scrollbar(self.frame_table, orient=tk.VERTICAL, command=self.tabla.yview)
        self.tabla.configure(yscroll=scrollbar.set)
        scrollbar.grid(row=0, column=1, sticky=tk.NS)

        # Select client
        self.tabla.bind('<<TreeviewSelect>>', self.mostrar_cliente)

        # Show table
        self.tabla.grid(row=0, column=0)
        self.frame_table.grid(row=1, column=1, padx=20)

    def show_buttons(self):
        self.frame_buttons = ttk.Frame()
        # Guardar Button
        add_btn = ttk.Button(self.frame_buttons, text='Guardar', command=self.validar_cliente)
        add_btn.grid(row=0, column=0, padx=30)
        # Eliminar Button
        delete_btn = ttk.Button(self.frame_buttons, text='Eliminar', command=self.eliminar_cliente)
        delete_btn.grid(row=0, column=1, padx=30)
        # Limpiar Button
        clear_btn = ttk.Button(self.frame_buttons, text='Limpiar', command=self.limpiar_data)
        clear_btn.grid(row=0, column=2, padx=30)

        # Button Style
        self.styles.configure('TButton', background='#FCC6BB')
        self.styles.map('TButton', background=[('active', '#0a9396')])
        # Button Frame Position
        self.frame_buttons.grid(row=2, column=0, columnspan=2, pady=20)

    def validar_cliente(self):
        if(self.nombre_txt.get() and self.apellido_txt.get() and self.membresia_txt.get()):
            if self.validar_membresia():
                self.guardar_cliente()
            else:
                showerror(title='Error', message='El valor de membresia no es numérico')
                self.membresia_txt.delete(0, tk.END)
                self.membresia_txt.focus_set()
        else:
            showerror(title='Error', message='Llenar todo el formulario')
            self.nombre_txt.focus_set()

    def validar_membresia(self):
        try:
            int(self.membresia_txt.get())
            return True
        except:
            return False

    def guardar_cliente(self):
        nombre = self.nombre_txt.get()
        apellido = self.apellido_txt.get()
        membresia = self.membresia_txt.get()
        # Validamos ID
        if self.id_cliente is None:
            cliente = Cliente(nombre=nombre, apellido=apellido, membresia=membresia)
            ClienteDAO.insertar(cliente)
            showinfo(title='Aregar', message='Cliente agregado')
        else: # Actualizar cliente existente
            cliente = Cliente(self.id_cliente, nombre, apellido, membresia)
            ClienteDAO.actualizar(cliente)
            showinfo(title='Actualizar', message='Cliente actualizado')

        # Mostramos los datos y se limpia el formulario
        self.reload_data()

    def mostrar_cliente(self, event):
        valor_seleccionado = self.tabla.selection()[0]
        valor = self.tabla.item(valor_seleccionado)
        cliente_seleccionado = valor['values']
        # Recuperamos los valores del cliente seleccionado
        self.id_cliente = cliente_seleccionado[0]
        nombre = cliente_seleccionado[1]
        apellido = cliente_seleccionado[2]
        membresia = cliente_seleccionado[3]
        # Limpiamos formulario
        self.limpiar_formulario()
        # Cargar valores en el formulario
        self.nombre_txt.insert(0, nombre)
        self.apellido_txt.insert(0, apellido)
        self.membresia_txt.insert(0, membresia)

    def reload_data(self):
        # Vuelve a mostrar la tabla con los nuevos datos
        self.show_table()
        #Limpiamos los datos
        self.limpiar_data()

    def eliminar_cliente(self):
        if self.id_cliente is None:
            showerror(title='Error', message='Selecciona un cliente a eliminar')
        else:
            cliente = Cliente(id=self.id_cliente)
            ClienteDAO.eliminar(cliente)
            showinfo(title='Eliminar', message='Cliente eliminado')
            self.reload_data()

    def limpiar_data(self):
        self.limpiar_formulario()
        self.id_cliente = None

    def limpiar_formulario(self):
        self.nombre_txt.delete(0, tk.END)
        self.apellido_txt.delete(0, tk.END)
        self.membresia_txt.delete(0, tk.END)

if __name__ == '__main__':
    app = App()
    app.mainloop()