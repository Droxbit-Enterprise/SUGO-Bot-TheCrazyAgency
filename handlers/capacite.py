from aiogram import Router, F
from aiogram.types import Message, FSInputFile, InputMediaPhoto
from aiogram.types import Message
from aiogram.fsm.context import FSMContext
from aiogram.types import ReplyKeyboardRemove
from states import CapaciteStates, MenuStates, CapaciteStates
from functions import *
from config import *
from utils.api import *

capacite_router = Router()

#############-------------- Inicio de Capacitacion Perfil Inicial --------------#############
# Despues de que el usuario se haya enviado la soli a la agencia se inicia la capacitacion
@capacite_router.message(CapaciteStates.capacitacion_inicio)
async def capacitacion_inicio(message: Message, state: FSMContext):
    texto = message.text.lower()
    if any(x in texto for x in ["si", "sí", "s", "yes"]):
        video = FSInputFile(VIDEO_URL+"configurar-perfil.mp4")
        await message.bot.send_video(
            message.chat.id,
            video=video, width=720, height=1600, supports_streaming=True, request_timeout=120,
            caption="🎓 Módulo 1\n\n"
            "En este video aprenderás cómo configurar correctamente tu perfil."
        )
        await asyncio.sleep(0.2)
        video = FSInputFile(VIDEO_URL+"gestion-momentos.mp4")
        await message.bot.send_video(
            message.chat.id,
            video=video, width=720, height=1600, supports_streaming=True, request_timeout=120,
            caption="✅ Gestiónar Momentos"
        )
        await asyncio.sleep(0.2)
        await message.answer(
            "💎 ¿Quedó claro este módulo?",
            reply_markup=botones_si_no()
        )
        await state.set_state(CapaciteStates.capacitacion_video_1)


    elif any(x in texto for x in ["no", "n", "not"]):
        await asyncio.sleep(0.2)
        await message.answer(
            "Perfecto señorita 🩵\n"
            "Podrás acceder a la capacitación más adelante.\n\n"
            "Para volver a hablar conmigo escribeme un Hola o /start y estaré aqui para atenderte que tengas bonito dia."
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

#############-------------- Videos de Verificaciones y Etiquetas --------------#############
@capacite_router.message(CapaciteStates.capacitacion_video_1)
async def capacitacion_video_1(message: Message, state: FSMContext):
    texto = message.text.lower()
    if any(x in texto for x in ["si", "sí", "s", "yes"]):
        video = FSInputFile(VIDEO_URL+"verificaciones-y-etiquetas.mp4")
        await message.bot.send_video(
            message.chat.id,
            video=video, width=720, height=1600, supports_streaming=True, request_timeout=120,
            caption="🎓 MÓDULO 2 - VERIFICACIONES\n\n"
                    "En este video aprenderás cómo realizar correctamente las verificaciones de tu cuenta.\n\n"
                    "✅ Verificación básica\n"
                    "✅ Seguridad de la cuenta\n"
                    "✅ Buenas prácticas\n\n"
                    "Estas verificaciones ayudan a proteger tu perfil."
        )
        await asyncio.sleep(0.2)
        await message.answer(
            "💎 ¿Quedó claro este módulo?",
            reply_markup=botones_si_no()
        )
        await state.set_state(CapaciteStates.capacitacion_reglas)


    elif any(x in texto for x in ["no", "n", "not"]):
        await asyncio.sleep(0.2)
        await message.answer(
            "🩵 No te preocupes señorita.\n\n"
            "Te recomiendo volver a ver el video con calma y aplicar cada uno de los pasos mostrados.\n\n"
            "La capacitación es importante porque te ayudará a evitar errores y aprovechar mejor la plataforma 💎.\n\n"
            "👉 Cuando termines de revisarlo nuevamente, dime:\n"
            "¿Ahora sí quedó claro este módulo?",
            reply_markup=botones_si_no()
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
        
#############-------------- capacitacion_reglas --------------#############
@capacite_router.message(CapaciteStates.capacitacion_reglas)
async def capacitacion_video_5(message: Message, state: FSMContext):
    texto = message.text.lower()
    if any(x in texto for x in ["si", "sí", "s", "yes"]):
        await message.answer(
            "📋 REGLAS DE SUGO Y DE NUESTRA AGENCIA\n\n"
            "Señorita, este es uno de los módulos más importantes de toda la capacitación. 🩵\n\n"
            "Por favor revisa cuidadosamente todas las reglas de SUGO y las normas de nuestra agencia, ya que el incumplimiento puede ocasionar sanciones, restricciones o incluso la eliminación permanente de tu cuenta.\n\n"
            "Lee todas las imágenes y luego mira el video completo antes de continuar con los siguientes módulos."            
        )
        media = [
            InputMediaPhoto(
                media=FSInputFile(IMG_URL+"reglas-sugo.png"),
                caption="📌 Reglas de SUGO y de nuestra agencia"
            ),
            InputMediaPhoto(
                media=FSInputFile(IMG_URL+"reglas.png")
            ),
            InputMediaPhoto(
                media=FSInputFile(IMG_URL+"reglas-basicas.png")
            )
        ]
        await message.bot.send_media_group(chat_id=message.chat.id, media=media) 
        await message.answer(
            "🎥 Ahora mira el video completo con la explicación detallada de las reglas:\n\n"
            "https://youtu.be/a4U6N7E7ras?si=nfkjBaEG-PE2Xk21\n\n"
            "⚠️ Es importante que entiendas estas normas para evitar sanciones y mantener tu cuenta segura."
        )
        await asyncio.sleep(0.2)
        await message.answer(
            "💎 ¿Quedó claro este módulo?",
            reply_markup=botones_si_no()
        )
        await state.set_state(CapaciteStates.capacitacion_final)

    elif any(x in texto for x in ["no", "n", "not"]):
        await asyncio.sleep(0.2)
        await message.answer(
            "🩵 No te preocupes señorita.\n\n"
            "Te recomiendo volver a ver el video con calma y aplicar cada uno de los pasos mostrados.\n\n"
            "La capacitación es importante porque te ayudará a evitar errores y aprovechar mejor la plataforma 💎.\n\n"
            "👉 Cuando termines de revisarlo nuevamente, dime:\n"
            "¿Ahora sí quedó claro este módulo?",
            reply_markup=botones_si_no()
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

#############-------------- capacitacion_video_2 --------------#############
# @capacite_router.message(CapaciteStates.capacitacion_video_2)
# async def capacitacion_video_2(message: Message, state: FSMContext):
#     texto = message.text.lower()
#     if any(x in texto for x in ["si", "sí", "s", "yes"]):
#         video = FSInputFile(VIDEO_URL+"configurar-perfil.mp4")
#         await message.bot.send_video(
#             message.chat.id,
#             video=video, width=720, height=1600, supports_streaming=True, request_timeout=120,
#             caption="🎓 MÓDULO 3 - ETIQUETAS Y ESTADÍSTICAS\n\n"
#                     "En este video aprenderás cómo funcionan las etiquetas y las estadísticas.\n\n"
#                     "✅ Etiquetas del perfil\n"
#                     "✅ Métricas importantes\n"
#                     "✅ Rendimiento diario\n"
#                     "✅ Seguimiento de resultados"
#         )
#         await asyncio.sleep(0.2)
#         await message.answer(
#             "💎 ¿Quedó claro este módulo?",
#             reply_markup=botones_si_no()
#         )
#         await state.set_state(CapaciteStates.capacitacion_video_3)


#     elif any(x in texto for x in ["no", "n", "not"]):
#         await asyncio.sleep(0.2)
#         await message.answer(
#             "🩵 No te preocupes señorita.\n\n"
#             "Te recomiendo volver a ver el video con calma y aplicar cada uno de los pasos mostrados.\n\n"
#             "La capacitación es importante porque te ayudará a evitar errores y aprovechar mejor la plataforma 💎.\n\n"
#             "👉 Cuando termines de revisarlo nuevamente, dime:\n"
#             "¿Ahora sí quedó claro este módulo?",
#             reply_markup=botones_si_no()
#         )
#         return 
#     else:
#         photo = FSInputFile(IMG_URL+"Menu-Telegram.png")
#         await message.bot.send_photo(
#             message.chat.id,
#             photo=photo,
#             caption="No entendí tu respuesta señorita 💎\n"
#                     "¿Ya te registraste con una cuenta en SUGO?\n\n"
#                     "Mira para elegir una Opcion abre el menu de opciones.\n\n",
#                     reply_markup=botones_si_no()
#         )

#############-------------- capacitacion_video_3 --------------#############
# @capacite_router.message(CapaciteStates.capacitacion_video_3)
# async def capacitacion_video_3(message: Message, state: FSMContext):
#     texto = message.text.lower()
#     if any(x in texto for x in ["si", "sí", "s", "yes"]):
#         video = FSInputFile(VIDEO_URL+"configurar-perfil.mp4")
#         await message.bot.send_video(
#             message.chat.id,
#             video=video, width=720, height=1600, supports_streaming=True, request_timeout=120,
#             caption="🎓 MÓDULO 4 - CÓMO GENERAR INGRESOS\n\n"
#                     "En este video aprenderás algunas estrategias básicas para generar mejores resultados.\n\n"
#                     "✅ Sistema de regalos\n"
#                     "✅ Ranking de usuarios\n"
#                     "✅ Interacción con visitantes\n"
#                     "✅ Constancia y permanencia\n\n"
#                     "Recuerda que tus resultados dependen de tu compromiso y dedicación."
#         )
#         await asyncio.sleep(0.2)
#         await message.answer(
#             "💎 ¿Quedó claro este módulo?",
#             reply_markup=botones_si_no()
#         )
#         await state.set_state(CapaciteStates.capacitacion_video_4)


#     elif any(x in texto for x in ["no", "n", "not"]):
#         await asyncio.sleep(0.2)
#         await message.answer(
#             "🩵 No te preocupes señorita.\n\n"
#             "Te recomiendo volver a ver el video con calma y aplicar cada uno de los pasos mostrados.\n\n"
#             "La capacitación es importante porque te ayudará a evitar errores y aprovechar mejor la plataforma 💎.\n\n"
#             "👉 Cuando termines de revisarlo nuevamente, dime:\n"
#             "¿Ahora sí quedó claro este módulo?",
#             reply_markup=botones_si_no()
#         )
#         return 
#     else:
#         photo = FSInputFile(IMG_URL+"Menu-Telegram.png")
#         await message.bot.send_photo(
#             message.chat.id,
#             photo=photo,
#             caption="No entendí tu respuesta señorita 💎\n"
#                     "¿Ya te registraste con una cuenta en SUGO?\n\n"
#                     "Mira para elegir una Opcion abre el menu de opciones.\n\n",
#                     reply_markup=botones_si_no()
#         )

#############-------------- capacitacion_video_4 --------------#############
# @capacite_router.message(CapaciteStates.capacitacion_video_4)
# async def capacitacion_video_4(message: Message, state: FSMContext):
#     texto = message.text.lower()
#     if any(x in texto for x in ["si", "sí", "s", "yes"]):
#         video = FSInputFile(VIDEO_URL+"configurar-perfil.mp4")
#         await message.bot.send_video(
#             message.chat.id,
#             video=video, width=720, height=1600, supports_streaming=True, request_timeout=120,
#             caption="🎓 MÓDULO 5 - RETIROS\n\n"
#                     "En este video aprenderás cómo realizar retiros dentro de la plataforma.\n\n"
#                     "✅ Métodos disponibles\n"
#                     "✅ Fechas de retiro\n"
#                     "✅ Recomendaciones importantes\n"
#                     "✅ Seguimiento de pagos"
#         )
#         await asyncio.sleep(0.2)
#         await message.answer(
#             "💎 ¿Quedó claro este módulo?",
#             reply_markup=botones_si_no()
#         )
#         await state.set_state(CapaciteStates.capacitacion_video_5)


#     elif any(x in texto for x in ["no", "n", "not"]):
#         await asyncio.sleep(0.2)
#         await message.answer(
#             "🩵 No te preocupes señorita.\n\n"
#             "Te recomiendo volver a ver el video con calma y aplicar cada uno de los pasos mostrados.\n\n"
#             "La capacitación es importante porque te ayudará a evitar errores y aprovechar mejor la plataforma 💎.\n\n"
#             "👉 Cuando termines de revisarlo nuevamente, dime:\n"
#             "¿Ahora sí quedó claro este módulo?",
#             reply_markup=botones_si_no()
#         )
#         return 
#     else:
#         photo = FSInputFile(IMG_URL+"Menu-Telegram.png")
#         await message.bot.send_photo(
#             message.chat.id,
#             photo=photo,
#             caption="No entendí tu respuesta señorita 💎\n"
#                     "¿Ya te registraste con una cuenta en SUGO?\n\n"
#                     "Mira para elegir una Opcion abre el menu de opciones.\n\n",
#                     reply_markup=botones_si_no()
#         )
        
#############-------------- capacitacion_video_5 --------------#############
# @capacite_router.message(CapaciteStates.capacitacion_video_5)
# async def capacitacion_video_5(message: Message, state: FSMContext):
#     texto = message.text.lower()
#     if any(x in texto for x in ["si", "sí", "s", "yes"]):
#         video = FSInputFile(VIDEO_URL+"configurar-perfil.mp4")
#         await message.bot.send_video(
#             message.chat.id,
#             video=video, width=720, height=1600, supports_streaming=True, request_timeout=120,
#             caption="🎓 MÓDULO 6 - RESUMEN DE LA APLICACIÓN\n\n"
#                     "En este video realizaremos un recorrido general por SUGO.\n\n"
#                     "✅ Menú principal\n"
#                     "✅ Herramientas importantes\n"
#                     "✅ Opciones del perfil\n"
#                     "✅ Funciones disponibles\n\n"
#                     "Con esto tendrás una visión general de toda la aplicación."
#         )
#         await asyncio.sleep(0.2)
#         await message.answer(
#             "💎 ¿Quedó claro este módulo?",
#             reply_markup=botones_si_no()
#         )
#         await state.set_state(CapaciteStates.capacitacion_final)


#     elif any(x in texto for x in ["no", "n", "not"]):
#         await asyncio.sleep(0.2)
#         await message.answer(
#             "🩵 No te preocupes señorita.\n\n"
#             "Te recomiendo volver a ver el video con calma y aplicar cada uno de los pasos mostrados.\n\n"
#             "La capacitación es importante porque te ayudará a evitar errores y aprovechar mejor la plataforma 💎.\n\n"
#             "👉 Cuando termines de revisarlo nuevamente, dime:\n"
#             "¿Ahora sí quedó claro este módulo?",
#             reply_markup=botones_si_no()
#         )
#         return 
#     else:
#         photo = FSInputFile(IMG_URL+"Menu-Telegram.png")
#         await message.bot.send_photo(
#             message.chat.id,
#             photo=photo,
#             caption="No entendí tu respuesta señorita 💎\n"
#                     "¿Ya te registraste con una cuenta en SUGO?\n\n"
#                     "Mira para elegir una Opcion abre el menu de opciones.\n\n",
#                     reply_markup=botones_si_no()
#         )

#############-------------- capacitacion_final --------------#############
@capacite_router.message(CapaciteStates.capacitacion_final)
async def capacitacion_final(message: Message, state: FSMContext):
    texto = message.text.lower()
    if any(x in texto for x in ["si", "sí", "s", "yes"]):
        datos = await state.get_data()
        app_user_id = datos.get("app_user_id")
        respuesta = await update_streamer_app_field(message.bot, app_user_id, {"app_name":"Sugo", "status": "is_capacite", "is_capacite": True})
        if respuesta.get("message") == 'Actualización exitosa':
            await asyncio.sleep(0.2)
            await message.answer(
                "🎉 ¡Felicidades señorita! 🎉\n\n"
                "Has completado correctamente la capacitación inicial de SUGO 💎.\n\n"
                "Ahora ya conoces las funciones principales de la aplicación, cómo configurar tu cuenta, cómo generar ingresos, cómo realizar retiros y las herramientas más importantes para desarrollar tu actividad dentro de la plataforma."
            )
            await asyncio.sleep(0.2)
            await message.answer(
                "📢 Te recomendamos unirte a nuestro grupo oficial para recibir novedades, avisos importantes, soporte y actualizaciones de la agencia:\n\n"
                "👉 https://t.me/+sUlkX1Q-JWgwMDBh"
            )
            await asyncio.sleep(0.2)
            await message.answer(
                "💰 Importante:\n\n"
                "Cada vez que realices un retiro dentro de SUGO, recuerda enviar una captura de pantalla al líder de la agencia para llevar un mejor control de los pagos.\n"
                "Recuerda que los dias de retiros se hacen un dia antes los dias martes, jueves y domingos y el dinero llega al dia siguiente por la mañana\n"
                "👤 Contacto:\n"
                "@thecrazyagency"
            )
            await asyncio.sleep(0.2)
            await message.answer(
                "🩵 Mientras tu solicitud es aprobada por nuestro equipo, ya puedes explorar las demás opciones disponibles.\n\n"
                "¿Qué deseas hacer ahora?",
                reply_markup=menu_principal()
            )
            await state.set_state(MenuStates.menu_principal)

    elif any(x in texto for x in ["no", "n", "not"]):
        await asyncio.sleep(0.2)
        await message.answer(
            "🩵 No te preocupes señorita.\n\n"
            "Te recomiendo volver a revisar el video con calma y navegar dentro de la aplicación siguiendo cada paso mostrado.\n\n"
            "La capacitación es importante para que puedas desenvolverte correctamente dentro de SUGO y aprovechar todas sus herramientas 💎.\n\n"
            "👉 Cuando termines de revisarlo nuevamente, dime:\n"
            "¿Ahora sí quedó claro este módulo?",
            reply_markup=botones_si_no()
        )
        return

    else:
        photo = FSInputFile(IMG_URL + "Menu-Telegram.png")
        await message.bot.send_photo(
            message.chat.id,
            photo=photo,
            caption=
                "No entendí tu respuesta señorita 💎\n\n"
                "Por favor selecciona una de las opciones del menú.",
            reply_markup=botones_si_no()
        )

