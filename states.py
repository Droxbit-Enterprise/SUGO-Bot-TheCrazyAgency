from aiogram.fsm.state import State, StatesGroup

class RegistroStates(StatesGroup):
    nombre = State()
    edad = State()
    pais = State()
    requisitos = State()
    telefono = State()
    nueva_o_antigua = State()
    id_antigua = State()
    validacion_creacion_cuenta = State()
    validacion_envio_cod_inv = State()
    creacion_cuenta = State()
    envia_solicitud = State()
    
class CapaciteStates(StatesGroup):
    capacitacion_inicio = State()

    capacitacion_video_1 = State() # Perfil
    capacitacion_video_2 = State() # Verificaciones
    capacitacion_video_3 = State() # Etiquetas y Estadisticas
    capacitacion_video_4 = State() # Generar Dinero
    capacitacion_video_5 = State() # Retiros
    capacitacion_video_6 = State() # Resumen App
    capacitacion_reglas = State() # Reglas
    capacitacion_final = State()  
    
    # perfi_y_verificaciones = State()
    # reglas = State()
    # como_generar = State()
    # retirar_dinero = State()
    # invitar_amigas = State()
    
class MenuStates(StatesGroup):
    menu_principal = State()
    menu_perfil_verificaciones = State()
