
from datetime import datetime
from zoneinfo import ZoneInfo
from config import *
from utils.api import get_withdrawal_days
from functions import send_sugo
import random

#############-------------- VERIFICAR RETIROS AUTOMÁTICAMENTE --------------
async def verificar_retiros_sugo(bot):
    # Fecha actual de Colombia
    ahora = datetime.now(ZoneInfo("America/Bogota"))
    # Día actual en inglés, igual que en la API
    dia_actual = ahora.strftime("%A").lower()
    dias_espanol = {
        "monday": "lunes",
        "tuesday": "martes",
        "wednesday": "miércoles",
        "thursday": "jueves",
        "friday": "viernes",
        "saturday": "sábado",
        "sunday": "domingo"
    }
    # Consultar API
    respuesta = await get_withdrawal_days(bot, "Sugo")
    if not isinstance(respuesta, dict) or respuesta.get("error"): 
        await bot.send_message(chat_id=GROUP_ID, message_thread_id=TOPIC_SOPORTE, text="❌ Error consultando retiros: "+respuesta)
        return
    
    dias = respuesta.get("days")
    if not isinstance(dias, list):
        await bot.send_message(chat_id=GROUP_ID, message_thread_id=TOPIC_SOPORTE, text="❌ Formato de API incorrecto")
        return

    # print("dia", dias_espanol[dia_actual], "-",ahora)
    
    # Buscar el día actual
    retiro_hoy = next((retiro for retiro in dias if retiro.get("day") == dia_actual), None)
    # print("retiro_hoy", retiro_hoy)
    if retiro_hoy:
        habilitado = retiro_hoy.get("enabled")
        observacion = retiro_hoy.get("observation") or ""
        nombre_dia = dias_espanol[dia_actual]
        
    # Busca el Dia proximo
    proximo = None
    if dias_espanol[dia_actual]=="martes" or dias_espanol[dia_actual]=="miércoles":
        proximo = "thursday"
    elif dias_espanol[dia_actual]=="jueves" or dias_espanol[dia_actual]=="viernes" or dias_espanol[dia_actual]=="sábado":
        proximo = "sunday"
    elif dias_espanol[dia_actual]=="domingo" or dias_espanol[dia_actual]=="lunes":
        proximo = "tuesday"        
    proximo_retiro = next((retiro for retiro in dias if retiro.get("day") == proximo), None)
    # print("proximo_retiro", proximo_retiro)
    habilitado_proximo = proximo_retiro.get("enabled")
    observacion_proximo = proximo_retiro.get("observation") or ""
    nombre_dia_proximo = dias_espanol[proximo]
    
    # Validar estado
    if retiro_hoy and not isinstance(habilitado, bool):
        await bot.send_message(chat_id=GROUP_ID, message_thread_id=TOPIC_SOPORTE, text="❌ Estado de retiro inválido")
        return

    # Si hay retiro
    if retiro_hoy:
        if habilitado:
            if observacion:
                motivo = observacion or "No se ha especificado un motivo."
                mensajes = [
                    ("💰 ¡Buenas tardes, señoritas! 🩵\n\n"
                        f"Les recuerda Susi que hoy {nombre_dia} tenemos día de retiro disponible en SUGO. 💎\n\n"
                        f"📋 Motivo: {motivo}\n\n"
                        "⏰ Recuerden realizar sus solicitudes antes de las 10:45 PM, hora Colombia 🇨🇴.\n\n"
                        "No dejen sus retiros para última hora.\n\n"
                        "¡Les deseo muchos éxitos! ✨\n\n"
                        "Con cariño,\nSusi 🩵"),
                    ("🌸 ¡Hola, mis chicas hermosas! 🩵\n\n"
                        f"Paso por aquí para recordarles que hoy {nombre_dia} es día de retiro en SUGO. 💰\n\n"
                        f"📋 Motivo: {motivo}\n\n"
                        "🇨🇴 Tienen hasta antes de las 10:45 PM, hora Colombia, para realizar sus solicitudes.\n\n"
                        "Organícense con tiempo y no dejen pasar esta oportunidad. ✨\n\n"
                        "Un abracito virtual,\nSusi 💎"),
                    ("✨ ¡Atención, familia SUGO! 💎\n\n"
                        f"Hoy {nombre_dia} tenemos retiros habilitados. 🎉\n\n"
                        "💰 Si tienen saldo disponible para retirar, recuerden realizar su solicitud.\n\n"
                        f"📋 Motivo: {motivo}\n\n"
                        "⏰ Hora límite: antes de las 10:45 PM de Colombia 🇨🇴.\n\n"
                        "¡Que tengan una tarde maravillosa!\n\n"
                        "Con cariño,\nSusi 🩵"),
                    ("🩵 ¡Señoritas, llegó Susi con un recordatorio importante!\n\n"
                        f"Hoy {nombre_dia} es uno de nuestros días de retiro en SUGO. 💸\n\n"
                        "📢 No olviden revisar sus cuentas y solicitar sus retiros disponibles.\n\n"
                        f"📋 Motivo: {motivo}\n\n"
                        "🇨🇴 El plazo es hasta antes de las 10:45 PM, hora Colombia.\n\n"
                        "¡Recuerden que una buena organización hace la diferencia! 💎\n\n"
                        "Su asistente favorita,\nSusi 🩵"),
                    ("🌷 ¡Buenas tardes, mis reinas! 🩵\n\n"
                        f"Les tengo una buena noticia: hoy {nombre_dia} hay retiros disponibles en SUGO. 💰✨\n\n"
                        "Aprovechen para revisar sus saldos y realizar sus solicitudes con anticipación.\n\n"
                        f"📋 Motivo: {motivo}\n\n"
                        "⏰ Recuerden que el horario límite es antes de las 10:45 PM de Colombia 🇨🇴.\n\n"
                        "¡Les mando muchas buenas energías!\n\n"
                        "Con mucho cariño,\nSusi 💎")
                ]
            else:
                mensajes = [
                    ("💰 ¡Buenas tardes, señoritas! 🩵\n\n"
                        f"Les recuerda Susi que hoy {nombre_dia} tenemos día de retiro disponible en SUGO. 💎\n\n"
                        "⏰ Recuerden realizar sus solicitudes antes de las 10:45 PM, hora Colombia 🇨🇴.\n\n"
                        "No dejen sus retiros para última hora.\n\n"
                        "¡Les deseo muchos éxitos! ✨\n\n"
                        "Con cariño,\nSusi 🩵"),
                    ("🌸 ¡Hola, mis chicas hermosas! 🩵\n\n"
                        f"Paso por aquí para recordarles que hoy {nombre_dia} es día de retiro en SUGO. 💰\n\n"
                        "🇨🇴 Tienen hasta antes de las 10:45 PM, hora Colombia, para realizar sus solicitudes.\n\n"
                        "Organícense con tiempo y no dejen pasar esta oportunidad. ✨\n\n"
                        "Un abracito virtual,\nSusi 💎"),
                    ("✨ ¡Atención, familia SUGO! 💎\n\n"
                        f"Hoy {nombre_dia} tenemos retiros habilitados. 🎉\n\n"
                        "💰 Si tienen saldo disponible para retirar, recuerden realizar su solicitud.\n\n"
                        "⏰ Hora límite: antes de las 10:45 PM de Colombia 🇨🇴.\n\n"
                        "¡Que tengan una tarde maravillosa!\n\n"
                        "Con cariño,\nSusi 🩵"),
                    ("🩵 ¡Señoritas, llegó Susi con un recordatorio importante!\n\n"
                        f"Hoy {nombre_dia} es uno de nuestros días de retiro en SUGO. 💸\n\n"
                        "📢 No olviden revisar sus cuentas y solicitar sus retiros disponibles.\n\n"
                        "🇨🇴 El plazo es hasta antes de las 10:45 PM, hora Colombia.\n\n"
                        "¡Recuerden que una buena organización hace la diferencia! 💎\n\n"
                        "Su asistente favorita,\nSusi 🩵"),
                    ("🌷 ¡Buenas tardes, mis reinas! 🩵\n\n"
                        f"Les tengo una buena noticia: hoy {nombre_dia} hay retiros disponibles en SUGO. 💰✨\n\n"
                        "Aprovechen para revisar sus saldos y realizar sus solicitudes con anticipación.\n\n"
                        "⏰ Recuerden que el horario límite es antes de las 10:45 PM de Colombia 🇨🇴.\n\n"
                        "¡Les mando muchas buenas energías!\n\n"
                        "Con mucho cariño,\nSusi 💎")
                ]
        # Si NO hay retiro
        else:
            motivo = observacion or "No se ha especificado un motivo."
            mensajes = [
                ("⚠️ ¡Atención, señoritas! 🩵\n\n"
                    f"Les informa Susi que hoy {nombre_dia} NO tendremos retiros disponibles en SUGO.\n\n"
                    f"📋 Motivo: {motivo}\n\n"
                    "Por favor, tengan presente esta información para organizar sus próximos retiros.\n\n"
                    "Con cariño,\nSusi 💎"),
                ("🌸 ¡Hola, mis chicas! 🩵\n\n"
                    "Paso por aquí con una información importante.\n\n"
                    f"🚫 Los retiros correspondientes a hoy {nombre_dia} se encuentran suspendidos.\n\n"
                    f"📋 Motivo: {motivo}\n\n"
                    "Les recomiendo estar pendientes de nuestros próximos comunicados.\n\n"
                    "Un abracito,\nSusi 🩵"),
                ("📢 ¡Comunicado importante para nuestra familia SUGO! 💎\n\n"
                    f"Señoritas, les informamos que hoy {nombre_dia} NO habrá retiros disponibles.\n\n"
                    f"📝 Información: {motivo}\n\n"
                    "Agradecemos que tengan presente esta novedad al organizar sus solicitudes.\n\n"
                    "Atentamente,\nSusi 🩵"),
                ("🩵 ¡Mis reinas, un momentico de atención!\n\n"
                    f"Hoy {nombre_dia} tenemos una novedad con los retiros de SUGO.\n\n"
                    "⚠️ Los retiros NO están habilitados para este día.\n\n"
                    f"📋 Motivo: {motivo}\n\n"
                    "No se preocupen, estaremos compartiendo cualquier actualización importante por este grupo.\n\n"
                    "Con cariño,\nSusi 💎"),
                ("🌷 ¡Hola, señoritas! Aquí Susi con un aviso importante. 🩵\n\n"
                    f"Les recuerdo que hoy {nombre_dia} no tendremos retiros disponibles en SUGO. 🚫\n\n"
                    f"📋 Motivo: {motivo}\n\n"
                    "Les recomiendo organizar sus solicitudes teniendo en cuenta esta información.\n\n"
                    "Gracias por estar siempre pendientes de nuestros avisos. ✨\n\n"
                    "Su asistente,\nSusi 🩵")
            ]
        mensaje = random.choice(mensajes)     
        # print(mensaje)
        # Publicar en el grupo SUGO - 9931
        await bot.send_message(
            chat_id=GROUP_ID_ADMIN,
            message_thread_id=TOPIC_ADMIN_RETIRO,
            text=mensaje
        )
    
    # print("habilitado_proximo", habilitado_proximo)
    if habilitado_proximo==False:
        motivo = observacion_proximo or "No se ha especificado un motivo."
        mensajes_proximos = [
            ("📢 ¡Atención, señoritas! 🩵\n\n"
                "Les habla Susi con un aviso importante.\n\n"
                f"⚠️ El próximo {nombre_dia_proximo} NO tendremos retiros disponibles en SUGO.\n\n"
                f"📋 Motivo: {motivo}\n\n"
                "Les recomiendo organizar sus solicitudes con anticipación."),
            ("🌸 ¡mis chicas hermosas! 🩵\n\n"
                "Paso por aquí para compartirles una novedad importante.\n\n"
                f"🚫 El próximo {nombre_dia_proximo} los retiros estarán suspendidos.\n\n"
                f"📝 Razón: {motivo}\n\n"
                "Por favor, tengan presente esta información para planificar sus próximos retiros."),
            ("💎 ¡Comunicado para nuestra familia SUGO! 📢\n\n"
                f"Señoritas, les informamos que el próximo {nombre_dia_proximo} NO habrá retiros disponibles.\n\n"
                f"📋 Motivo de la suspensión: {motivo}\n\n"
                "Les estaremos informando si se presenta alguna novedad."),
            ("🩵 ¡Mis reinas, un momentico de atención!\n\n"
                "Susi viene con un recordatorio para que puedan organizarse mejor. ✨\n\n"
                f"⚠️ El próximo {nombre_dia_proximo} no estará habilitada la opción de retiros en SUGO.\n\n"
                f"📋 ¿Por qué? {motivo}\n\n"
                "Recuerden estar pendientes de los próximos avisos de la agencia."),
            ("🌷 ¡Señoritas! información importante. 🩵\n\n"
                f"Les aviso con anticipación que el próximo {nombre_dia_proximo} NO tendremos día de retiro en SUGO. 🚫\n\n"
                f"📋 Motivo: {motivo}\n\n"
                "Tengan en cuenta esta novedad y organicen sus solicitudes con tiempo.\n\n"
                "Gracias por estar siempre pendientes de nuestros comunicados. ✨")
        ]
        mensaje_proximo = random.choice(mensajes_proximos)
        # print(mensaje_proximo)
        # Publicar en el grupo SUGO - 9931
        await bot.send_message(
            chat_id=GROUP_ID_ADMIN,
            message_thread_id=TOPIC_ADMIN_RETIRO,
            text=mensaje_proximo
        )        
    