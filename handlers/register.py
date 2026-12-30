from aiogram import Router, F
from aiogram.types import Message, FSInputFile, InputMediaPhoto
from aiogram.fsm.context import FSMContext
from aiogram.types import ReplyKeyboardRemove
from states import RegistroStates, MenuStates, CapaciteStates
from handlers.menu import menu_principal
from functions import *
from config import *
from utils.api import *

register_router = Router()

#############-------------- REGISTRAR NOMBRE --------------✅#############
@register_router.message(RegistroStates.nombre)
async def registrar_nombre(message: Message, state: FSMContext):
    texto  = message.text.strip()   
    partes = texto.split()
    nombre = partes[0]
    apellidos = None
    if len(partes) == 4:
        apellidos = " ".join(partes[2:]) 
    else:        
        apellidos = " ".join(partes[1:]) if len(partes) > 1 else ""
        
    try: 
        telegram_id = message.from_user.id
        await state.update_data(telegram_id=telegram_id, full_name=texto, nombre=nombre, origin_bot=ORIGIN_BOT)
        datos = await state.get_data()
        respuesta = await register_streamer(message.bot, datos)
        # print("\nREGISTRO Nombre:", respuesta)        
        await state.update_data(streamer=respuesta.get("streamer"))
        datos = await state.get_data()
        if respuesta.get("message") == 'Registro exitoso':        
            await asyncio.sleep(0.2)
            await message.answer(
                f"Perfecto señorita {nombre} 🩵 espero estés bien.\n\n"
                f"Nos complace saber que quieres trabajar con nosotros.\n\n"
                "👉 ¿Eres mayor de 18?",
                reply_markup=botones_si_no()
            )
            await state.set_state(RegistroStates.edad)
    except ValueError as e:
        await send_soporte(
            message.bot,
            f"La chica al registrar su Nombre no se registró correctamente\n"
            f"Revisar los servidores o API\n"
            f"💬 {e}"
        )
        await message.answer(
            "Señorita estamos teniendo problemas en nuestros servidores…💎\n"
            "Nuestro Líder resolverá el problema y podrás continuar con tu registro\n"
            "Puedes dejarnos tu nombre nuevamente en 5 minutos."
        )

#############-------------- REGISTRAR EDAD --------------✅############# 
@register_router.message(RegistroStates.edad)
async def confirmar_mayor_edad(message: Message, state: FSMContext):
    texto = message.text.lower()
    telegram_id = message.from_user.id 
    if any(x in texto for x in ["si", "sí", "s", "yes"]):
        try:
            respuesta = await update_streamer_fields(message.bot, telegram_id, {"is_adult": True, "is_under_18":False})
            # print("\nREGISTRO Mayor de Edad:", respuesta)
            await state.update_data(is_adult=1)       
            if respuesta.get("message") == 'Actualización exitosa':  
                await asyncio.sleep(0.2)
                await message.answer(
                    "Claro señorita ahora…💎\n"
                    "👉 ¿De qué país eres?",
                    reply_markup=botones_paises()
                )
                await state.set_state(RegistroStates.pais)
        except ValueError as e:
            await send_soporte(
                message.bot,
                f"La chica al confirmar que es mayor de edad no se actualizó correctamente\n"
                f"Revisar los servidores o API\n"
                f"💬 {e}"
            )
            await message.answer(
                "Señorita estamos teniendo problemas en nuestros servidores…💎\n"
                "Nuestro Líder resolverá el problema y podrás continuar con tu registro\n"
                "Puedes dejarnos saber si eres mayor de 18 años nombre nuevamente en 5 minutos\n"
                "Puedes Responder si o no.",
                reply_markup=botones_si_no()
            )


    elif any(x in texto for x in ["no", "No", "n", "not"]):
        respuesta = await update_streamer_fields(message.bot, telegram_id, {"is_under_18": True})
        # print("\nREGISTRO es menor de Edad:", respuesta)
        await state.update_data(is_under_18=1)       
        if respuesta.get("message") == 'Actualización exitosa':
            await asyncio.sleep(0.2)
            await message.answer(
                "Lo siento señorita 🩵, por ahora no puedes continuar.\n"
                "Si deseas volver a empezar cuando seas mayor de edad, solo escribe *hola* o usa el comando /start 💎",
                reply_markup=ReplyKeyboardRemove()
            )        
            await send_sugo(
                message.bot,
                f"⚠️ Notificación SUGO Bot\n\n"
                f"La chica es menor de edad\n"
                f"👤 @{message.from_user.username}\n"
                f"💬 Esta chica quiere trabajar en SUGO pero, es menor de edad."
            )
            await state.clear()
            return
    else:
        photo = FSInputFile(IMG_URL+"Menu-Telegram.png")
        await message.bot.send_photo(
            message.chat.id,
            photo=photo,
            caption="No entendí tu respuesta señorita 💎\n"
                    "¿eres mayor de 18?\n\n"
                    "Mira para elegir una Opcion abre el menu de opciones.\n\n",
                    reply_markup=botones_si_no()
        )
        
#############-------------- REGISTRAR PAIS --------------✅############# 
@register_router.message(RegistroStates.pais)
async def registrar_pais(message: Message, state: FSMContext):
    texto = message.text.strip()
    pais_codigo = None
    for code, label in COUNTRY_CHOICES:
        if texto == label:
            pais_codigo = code
            break
    if pais_codigo:
        try:
            telegram_id = message.from_user.id 
            respuesta = await update_streamer_fields(message.bot, telegram_id, {"country": pais_codigo})
            # print("\nREGISTRO País:", respuesta)
            await state.update_data(country=pais_codigo)     
            if respuesta.get("message") == 'Actualización exitosa':  
                await asyncio.sleep(0.2)
                await message.answer(
                    "Perfecto señorita 🩵\n"
                    "Antes de continuar, quiero contarte los requisitos para trabajar en SUGO:\n\n"
                    "📌 *Buena conexión a internet*\n"
                    "📌 *Un dispositivo móvil en buen estado*\n"
                    "📌 *Dedicar mínimo 6 horas diarias*\n\n"
                    "Lo que generes depende de tu dedicación, constancia y las estrategias que apliques.\n\n"
                    "👉 ¿Cumples con estos requisitos?",
                    reply_markup=botones_si_no()
                )
                await state.set_state(RegistroStates.requisitos)
        except ValueError as e:
            await send_soporte(
                message.bot,
                f"La chica al seleccionar su País, no se actualizó\n"
                f"Revisar los servidores o API\n"
                f"💬 {e}"
            )
            await message.answer(
                "Señorita estamos teniendo problemas en nuestros servidores…💎\n"
                "Nuestro Líder resolverá el problema y podrás continuar con tu registro\n"
                "Puedes Elegir tu país nuevamente en 5 minutos.\n",
                reply_markup=botones_paises()
            )  
    else:             
        photo = FSInputFile(IMG_URL+"Menu-Telegram.png")
        await message.bot.send_photo(
            message.chat.id,
            photo=photo,
            caption="Selecciona un país válido 🩵.\n\n"
                    "Mira para elegir una Opcion abre el menu de opciones.\n\n",
                    reply_markup=botones_paises()
        )
    
#############-------------- CONFIRMAR REQUISITOS --------------✅############# 
@register_router.message(RegistroStates.requisitos)
async def confirmar_requisitos(message: Message, state: FSMContext):
    texto = message.text.lower()
    if any(x in texto for x in ["si", "sí", "s", "yes"]):    
        try:
            telegram_id = message.from_user.id 
            respuesta = await update_streamer_fields(message.bot, telegram_id, {"accepts_requirements": True})
            # print("\nREGISTRO Requisitos:", respuesta)
            if respuesta.get("message") == 'Actualización exitosa':  
                await state.update_data(accepts_requirements=1)
                await asyncio.sleep(0.2)
                await message.answer(
                    "Perfecto señorita 🩵\n"
                    "👉 Para finalizar tu registro, dime tu número de este Telegram.\n"
                    "Solo 10 dígitos, sin el código de tu país.",
                    reply_markup=ReplyKeyboardRemove()
                )
                await state.set_state(RegistroStates.telefono)
        except ValueError as e:
            await send_soporte(
                message.bot,
                f"La chica al aceptar los requisitos, no se actualizó\n"
                f"Revisar los servidores o API\n"
                f"💬 {e}"
            )
            await message.answer(
                "Señorita estamos teniendo problemas en nuestros servidores…💎\n"
                "Nuestro Líder resolverá el problema y podrás continuar con tu registro\n"
                "Puedes confirmar que cumples todos los requisitos nuevamente en 5 minutos.\n",
                reply_markup=botones_si_no()
            )

    elif any(x in texto for x in ["no", "n", "not"]):
        await asyncio.sleep(0.2)
        await message.answer(
            "Entiendo señorita 🩵\n"
            "Por ahora no puedes trabajar en SUGO.\n"
            "Cuando cumplas los requisitos, puedes volver a escribir *hola*, o usar /start."
        )
        await state.clear()
        return    
    else:        
        photo = FSInputFile(IMG_URL+"Menu-Telegram.png")
        await message.bot.send_photo(
            message.chat.id,
            photo=photo,
            caption="No entendí tu respuesta señorita 💎\n"
                    "¿cumples con los requisitos?\n\n"
                    "Mira para elegir una Opcion abre el menu de opciones.\n\n",
                    reply_markup=botones_si_no()
        )
           
#############-------------- REGISTRAR Telegram --------------✅############# 
@register_router.message(RegistroStates.telefono)
async def registrar_telefono(message: Message, state: FSMContext):
    numero = message.text.strip()
    # Validar que sean solo números
    if not numero.isdigit():
        await message.answer("El número debe contener solo dígitos 🩵. Intenta nuevamente.")
        return
    # Validar longitud exacta
    if len(numero) != 10:
        await message.answer("El número debe tener exactamente 10 dígitos 🩵. Intenta nuevamente.")
        return        
    try:
        telegram_id = message.from_user.id 
        respuesta = await update_streamer_fields(message.bot, telegram_id, {"phone": numero})
        # print("\nREGISTRO Número:", respuesta)
        if respuesta.get("message") == 'Actualización exitosa': 
            await state.update_data(phone=numero, status="register")    
            data = await state.get_data() 
            await asyncio.sleep(0.2)
            await message.answer(
                "Perfecto señorita antes de continuar quiero saber si 🩵 "
                "¿Ya tienes una cuenta en SUGO y estás dentro de nuestra agencia o eres nueva?",
                reply_markup=botones_nueva_antigua()
            )            
            await state.set_state(RegistroStates.nueva_o_antigua)

    except ValueError as e:
        await send_soporte(
            message.bot,
            f"La chica al registrar su número  de Telegram, no se actualizó\n"
            f"Revisar los servidores o API\n"
            f"💬 {e}"
        )
        await message.answer(
            "Señorita estamos teniendo problemas en nuestros servidores…💎\n"
            "Nuestro Líder resolverá el problema y podrás continuar con tu registro\n"
            "Puedes darme tu número de Telegram nuevamente en 5 minutos.\n"
        )

#############-------------- VALIDAR SI ES NUEVA O ANTIGUA --------------############# 
@register_router.message(RegistroStates.nueva_o_antigua)
async def nueva_o_antigua(message: Message, state: FSMContext):    
    await asyncio.sleep(0.2) 
    data = await state.get_data()
    codigo_pais = COUNTRY_CODES.get(data["country"], "")
    telefono_completo = f"{codigo_pais}{data['phone']}"
    usuaria = f"@{message.from_user.username}"
    if usuaria == "@None":
        usuaria = f"t.me/{telefono_completo}"
        
    if "Soy nueva en SUGO" in message.text or "🆕 Soy nueva en SUGO" in message.text or "soy nueva en sugo" in message.text:
        await send_sugo(
            message.bot,
            f"⚠️ Notificación SUGO Bot\n\n"
            f"👤 {usuaria}\n"
            f"💬 La chica {data['full_name']} es nueva y empezó el registro para trabajar en SUGO."
        )       
        photo = FSInputFile(IMG_URL+"Como-descargar-SUGO.jpg")   
        await message.bot.send_photo(
            message.chat.id,
            photo=photo,
            caption="Perfecto señorita 🩵\n"
            "Ahora debes descargar la app de SUGO para continuar tu proceso.\n\n"
            "📲 Ingresa al siguiente enlace:\n"
            "👉 https://m-share.sugo.com/s/v1WSxo\n\n"
            "El enlace detecta tu dispositivo y te llevará al **App Store o Play Store** según corresponda.\n"
        )
        await asyncio.sleep(0.2) 
        media = [
            InputMediaPhoto(media=FSInputFile(IMG_URL+"Metodos-de-Registro.jpg"),
                caption=("Bien, una vez hayas instalado la app con el paso anterior.\n\n"
                         "Ahora te enseño a crear tu cuenta en Sugo.\n")),
            InputMediaPhoto(media=FSInputFile(IMG_URL+"Como-Crear-mi-cuenta.jpg")),
        ]
        await message.bot.send_media_group(chat_id=message.chat.id, media=media)   
        await asyncio.sleep(0.2) 
        await message.answer(
            "Listo señorita 🩵\n\n"
            "👉 ¿Ya se registró su cuenta en SUGO?",
            reply_markup=botones_si_no()
        )
        await state.set_state(RegistroStates.validacion_creacion_cuenta)
    
    elif "Ya tengo cuenta pero falta ingresar a su agencia" in message.text or "✅ Ya tengo cuenta pero falta ingresar a su agencia" in message.text or "ya tengo cuenta pero falta ingresar a su agencia" in message.text:
        await send_sugo(
            message.bot,
            f"⚠️ Notificación SUGO Bot\n\n"
            f"👤 {usuaria}\n"
            f"💬 La chica {data['full_name']} es nueva ya tiene su cuenta y empezó su ingreso a la agencia."
        )  
        await message.answer(
            "Perfecto señorita 🩵\n"
            "Veo que ya te has creado tu cuenta pero falta que envies la solicitud a nuestra agencia.\n"
            "Ahora sigue los pasos para continuar con tu registro.\n"
            "Ya te has creado tu cuenta en SUGO, ¿verdad?.\n",
            reply_markup=botones_si_no()
        )
        await state.set_state(RegistroStates.validacion_creacion_cuenta)

    elif "Ya estoy dentro de la agencia" in message.text or "🏢 Ya estoy dentro de la agencia" in message.text or "ya estoy dentro de la agencia" in message.text:
        await send_sugo(
            message.bot,
            f"⚠️ Notificación SUGO Bot\n\n"
            f"👤 {usuaria}\n"
            f"💬 La chica {data['full_name']} empezó su asociación de cuenta."
        )  
        photo = FSInputFile(IMG_URL+"copiar-id-perfil.jpg")
        await message.bot.send_photo(
            message.chat.id,
            photo=photo,
            caption="Perfecto señorita 🩵\n"
                    "Como ya eres antigua y llevas tiempo trabajando con nosotros\n"
                    "Ahora sigue los pasos para asociar tu cuenta, si no sabes donde esta tu ID.\n\n"
                    "Una vez Completes estos pasos envíame tu **ID de perfil** (lo verás en tu perfil dentro de la app).\n"
                    "Pegalo aqui no me envies fotos solo enviame el ID de tu Perfil\n",
                    reply_markup=ReplyKeyboardRemove()
        )
        await state.set_state(RegistroStates.id_antigua)

    else:        
        photo = FSInputFile(IMG_URL+"Menu-Telegram.png")
        await message.bot.send_photo(
            message.chat.id,
            photo=photo,
            caption="No entendí tu respuesta señorita 💎\n"
                    "Selecciona una opción válida 🩵.\n\n"
                    "Mira para elegir una Opcion abre el menu de opciones.\n\n",
                    reply_markup=botones_nueva_antigua()
        )

#############-------------- CONFIRMAR CREACIÓN DE SU CUENTA --------------############# 
@register_router.message(RegistroStates.validacion_creacion_cuenta)
async def confirmar_creacion_cuenta(message: Message, state: FSMContext):
    texto = message.text.lower()
    if any(x in texto for x in ["si", "sí", "s", "yes"]):   
        telegram_id = message.from_user.id 
        await asyncio.sleep(0.2)
        await message.answer(
            "Eso perfecto señorita 👏\n"
            "👉 Si ya estás dentro de Sugo lo siguiente es añadír el código de Verificación\n",
            reply_markup=ReplyKeyboardRemove()
        )        
        await asyncio.sleep(0.2)    
        photo = FSInputFile(IMG_URL+"Como-enviar-codigo-de-Invitacion.jpg")   
        await message.bot.send_photo(
            message.chat.id,
            photo=photo,
            caption="Mira señorita 🩵\n"
            "Ahora debes pegar el código de invitación MK1VKI que copiaste anteriormente acá."
        )        
        await asyncio.sleep(0.2) 
        photo = FSInputFile(IMG_URL+"No-Codigo-Invitacion.jpg")   
        await message.bot.send_photo(
            message.chat.id,
            photo=photo,
            caption="Listo, ¿ya enviaste el Código de invitación?\no ¿No le deja enviar el Código?"
                    "¿No te deja enviar el código de invitación?, no te preocupes puedes omitirlo.",
                    reply_markup=botones_cod_invitacion()
        ) 
        await state.set_state(RegistroStates.validacion_envio_cod_inv)

    elif any(x in texto for x in ["no", "n", "not"]):
        await asyncio.sleep(0.2)
        await message.answer(
            "Entiendo señorita 🩵\n"
            "Mira debes crear tu cuenta en Sugo para poder continuar\n\n"
            "Sigue los pasos como te explique anteriormente\n"
            "¿Ya te registraste con una cuenta en SUGO?"
        )
        return    
    else:
        photo = FSInputFile(IMG_URL+"Menu-Telegram.png")
        await message.bot.send_photo(
            message.chat.id,
            photo=photo,
            caption="No entendí tu respuesta señorita 💎\n"
                    "¿Ya te registraste con una cuenta en SUGO?\n\n"
                    "Mira para elegir una Opcion abre el menu de opciones.\n\n",
                    reply_markup=botones_si_no()
        )

#############-------------- CONFIRMAR ENVIO DE COD DE INVITACION --------------############# 
@register_router.message(RegistroStates.validacion_envio_cod_inv)
async def confirmar_envio_cod_inv(message: Message, state: FSMContext):
    texto = message.text.lower()
    await asyncio.sleep(0.2) 
    if "sí, ya lo envié" in texto or "Sí, ya lo envié" in texto:
        await message.answer(
            "Eso excelente señorita 👏\n"
            "👉 Sigamos entonces con el proceso de ingreso\n",
            reply_markup=ReplyKeyboardRemove()
        )  
        await asyncio.sleep(0.2) 
        photo = FSInputFile(IMG_URL+"copiar-id-perfil.jpg")   
        await message.bot.send_photo(
            message.chat.id,
            photo=photo,
            caption="Una vez Completes estos pasos envíame tu **ID de perfil** (lo verás en tu perfil dentro de la app)."
        ) 
        await state.set_state(RegistroStates.creacion_cuenta)

    elif "No, no me deja enviar el código" in texto or "no, no me deja enviar el código" in texto:
        photo = FSInputFile(IMG_URL+"No-Codigo-Invitacion.jpg")   
        await message.answer(
            "Andale, entiendo señorita 🩵\n"
            "No te deja enviar el código de invitación, pero no te preocupes puedes omitirlo.",
            reply_markup=ReplyKeyboardRemove()
        ) 
        await asyncio.sleep(0.2) 
        photo = FSInputFile(IMG_URL+"copiar-id-perfil.jpg")   
        await message.bot.send_photo(
            message.chat.id,
            photo=photo,
            caption="Por otro lado entonces, mira una vez Completes estos pasos envíame tu **ID de perfil** (lo verás en tu perfil dentro de la app)."
        ) 
        await state.set_state(RegistroStates.creacion_cuenta)
    else:
        photo = FSInputFile(IMG_URL+"Menu-Telegram.png")
        await message.bot.send_photo(
            message.chat.id,
            photo=photo,
            caption="No entendí tu respuesta señorita 💎\n"
                    "¿Ya enviaste el código de invitación?\n\n"
                    "Mira para elegir una Opcion abre el menu de opciones.\n\n",
                    reply_markup=botones_cod_invitacion()
        )
    
#############-------------- REGISTRAR ID COMO ANTIGUA Y YA DENTRO DE LA AGENCIA --------------############# 
@register_router.message(RegistroStates.id_antigua) 
async def registrar_id_antigua(message: Message, state: FSMContext):
    app_user_id = message.text.strip()

    if not app_user_id.isdigit():
        await message.answer("El ID debe ser numérico 🩵. Intenta nuevamente.")
        return
    
    try:
        datos = await state.get_data()
        await state.update_data( 
            app_user_id=app_user_id, request_agency_sent=True, accepted_by_leader=True,
            accepted_by_sugo=True, inside_agency=True, status="accept_app", app_name="Sugo",
        )
        datos = await state.get_data()
        respuesta = await register_streamer_app(message.bot, datos)
        if respuesta.get("message")=="App Asociada Correctamente":            
            # print("\nREGISTRO ID APP:", respuesta)
            # await message.answer(
            #     "Perfecto señorita 🩵\n"
            #     "Tu cuenta SUGO fue vinculada correctamente.\n"
            #     "Ya puedes usar el menú principal 💎."
            #     "¿Qué deseas hacer hoy?",
            #     reply_markup=menu_principal()
            # )
            # await state.set_state(MenuStates.menu_principal)
            await message.answer(
                "Perfecto señorita 🩵\n"
                "Tu cuenta SUGO fue vinculada correctamente."
            )
            await asyncio.sleep(0.2)
            await message.answer(
                "🎓 Mientras podemos comenzar la capacitación inicial de SUGO.\n\n"
                "En ella aprenderás cómo funciona la aplicación y cómo empezar correctamente.\n\n"
                "👉 ¿Deseas comenzar ahora?",
                reply_markup=botones_si_no()
            )
            await state.set_state(CapaciteStates.capacitacion_inicio)
        else:
            await send_soporte(
                message.bot,
                f"La chica al vincular su ID como Antigua, no se actualizó\n"
                f"Revisar el estado \n"
                f"💬 {respuesta}"
            )
            await message.answer(
                "Señorita estamos teniendo problemas en nuestros servidores…💎\n"
                "Nuestro Líder resolverá el problema y podrás continuar con tu asociación\n"
                "Puedes darme tu ID de SUGO nuevamente en 5 minutos.\n"
            )
        
    except ValueError as e:
        await send_soporte(
            message.bot,
            f"La chica al vincular su ID como Antigua, no se actualizó\n"
            f"Revisar los servidores o API\n"
            f"💬 {e}"
        )
        await message.answer(
            "Señorita estamos teniendo problemas en nuestros servidores…💎\n"
            "Nuestro Líder resolverá el problema y podrás continuar con tu asociación\n"
            "Puedes darme tu ID de SUGO nuevamente en 5 minutos.\n"
        )

#############-------------- RECIBIR ID DE SUGO --------------#############
@register_router.message(RegistroStates.creacion_cuenta)
async def recibir_id_app(message: Message, state: FSMContext):
    app_user_id = message.text.strip()
    if not app_user_id.isdigit():
        await message.answer("El ID debe ser numérico 🩵. Intenta nuevamente.")
        return
    try:
        datos = await state.get_data()
        await state.update_data(app_user_id=app_user_id, request_agency_sent=False, accepted_by_leader=False,
            accepted_by_sugo=False, inside_agency=False, status="send_id", app_name="Sugo", )
        datos = await state.get_data()
        respuesta = await register_streamer_app(message.bot, datos)
        if respuesta.get("message")=="App Asociada Correctamente":
            # print("\nREGISTRO ID APP:", respuesta)   
            await asyncio.sleep(0.2)
            await message.answer(
                "Vamos avanzando señorita 🩵\n"
                "Sigamos con el registro para ingresar a nuestra agencia.\n\n"
            )   
            media = [
                InputMediaPhoto(
                    media=FSInputFile(IMG_URL+"enviar-soli-paso1.jpg"), 
                    caption="Sigue al pie de la letra los Siguientes Pasos"
                ),
                InputMediaPhoto(
                    media=FSInputFile(IMG_URL+"enviar-soli-paso2.jpg")
                ),
                InputMediaPhoto(
                    media=FSInputFile(IMG_URL+"enviar-soli-paso3.jpg")
                ),
            ]
            await message.bot.send_media_group(chat_id=message.chat.id, media=media)
            await asyncio.sleep(0.2)
            await message.answer(
                "Me confirmas cuando hayas enviado la solicitud para notificarle a nuestro Líder y te pueda aceptar en nuestra agencia 🩵",
                reply_markup=botones_envio_soli_si_no()
            )
            await state.set_state(RegistroStates.envia_solicitud)
        else:
            await send_soporte(
                message.bot,
                f"La chica al registrar su ID {app_user_id}, no se actualizó\n"
                f"Revisar el estado \n"
                f"💬 {respuesta}"
            )
            await message.answer(
                "Señorita estamos teniendo problemas en nuestros servidores…💎\n"
                "Nuestro Líder resolverá el problema y podrás continuar con tu registro\n"
                "Puedes darme tu ID de SUGO nuevamente en 5 minutos.\n"
            )        
    except ValueError as e:
        await send_soporte(
            message.bot,
            f"La chica al registrar su ID, no se actualizó\n"
            f"Revisar los servidores o API\n"
            f"💬 {e}"
        )
        await message.answer(
            "Señorita estamos teniendo problemas en nuestros servidores…💎\n"
            "Nuestro Líder resolverá el problema y podrás continuar con tu registro\n"
            "Puedes darme tu ID de SUGO nuevamente en 5 minutos.\n"
        )

#############-------------- ENVÍO DE SOLICITUD --------------#############
@register_router.message(RegistroStates.envia_solicitud)
async def recibir_solicitud(message: Message, state: FSMContext):
    texto = message.text.lower()

    if "ya envié mi solicitud" in texto or "ya envie mi solicitud" in texto:
        datos = await state.get_data()
        telegram_id = message.from_user.id
        nombre = datos.get("nombre", "La streamer")
        app_user_id = datos.get("app_user_id")
        
        codigo_pais = COUNTRY_CODES.get(datos["country"], "")
        telefono_completo = f"{codigo_pais}{datos['phone']}"
        usuaria = f"@{message.from_user.username}"
        if usuaria == "@None":
            usuaria = f"t.me/{telefono_completo}"
        try:
            respuesta = await update_streamer_app_field(message.bot, app_user_id, {"app_name":"Sugo", "request_agency_sent":True, "status": "send_agency"})
            # print("respuesta - update_streamer_app_field", respuesta)
            # Notificar al grupo
            await send_sugo(
                message.bot,
                f"📩 *Nueva solicitud de ingreso - SUGO Bot*\n\n"
                f"👤 {usuaria}\n"
                f"🆔 Sugo ID: `{app_user_id}`\n"
                f"💎 {nombre} acaba de enviar su solicitud para ingresar a la agencia.\n"
                f"⚠️ Líder, revisa en la app de SUGO para aceptarla.\n\n"
                "Comandos: \n"
                f"Para aceptar a la Chica: /aceptar_lider_sugo {telegram_id}\n"
                f"Para confirmar que Sugo acepto a la chica: /aceptar_sugo {telegram_id}"
            )
            await asyncio.sleep(0.2)
            # Mensaje para la chica
            await message.answer(
                "Perfecto señorita 🩵\n"
                "Tu solicitud fue enviada correctamente.\n\n"
                "Ahora debes esperar a que nuestro Líder te acepte en la agencia.\n"
                "Yo te notificaré automáticamente cuando eso ocurra 💎.",
                reply_markup=ReplyKeyboardRemove()
            )            
            await asyncio.sleep(0.2)
            await message.answer(
                "🎓 Mientras esperas tu aprobación, podemos comenzar la capacitación inicial de SUGO.\n\n"
                "En ella aprenderás cómo funciona la aplicación y cómo empezar correctamente.\n\n"
                "👉 ¿Deseas comenzar ahora?",
                reply_markup=botones_si_no()
            )
            await state.set_state(CapaciteStates.capacitacion_inicio)
            # await message.answer(
            #     "Mientras tanto puedes ver nuestro menu principal🩵.\n"
            #     "¿Qué deseas hacer hoy?",
            #     reply_markup=menu_principal()
            # )
            # await state.set_state(MenuStates.menu_principal)
        except ValueError as e:
            await send_soporte(                
                message.bot,
                f"La chica al confirmar que envío su formulario de ingreso, no se actualizó\n"
                f"Revisar los servidores o API\n"
                f"💬 {e}"
            )
            await message.answer(
                "Señorita estamos teniendo problemas en nuestros servidores…💎\n"
                "Nuestro Líder resolverá el problema y podrás continuar con tu registro\n"
                "Puedes confirmarme nuevamente en 5 minutos.\n"
            )
    elif "No he enviado la solicitud" in texto or "no he enviado la solicitud" in texto:
        await asyncio.sleep(0.2)
        await message.answer(
            "Entiendo señorita 🩵\n"
            "Mira debes enviar la solicitud a nuestra agencia para poder continuar\n\n"
            "Sigue los pasos como te explique anteriormente\n"
            "¿Ya enviaste la solicitud a nuestra agencia?"
        )  
    else:
        await message.answer("Señorita no entendí tu respuesta 💎, ¿Ya enviaste la solicitud a nuestra agencia?")
