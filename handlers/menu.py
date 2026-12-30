from aiogram import Router, F
from aiogram.types import Message, FSInputFile, InputMediaPhoto
from aiogram.fsm.context import FSMContext
from aiogram.types import ReplyKeyboardRemove
from states import RegistroStates, MenuStates, CapaciteStates
from functions import *
from config import *
from utils.api import *

menu_router = Router()

#############-------------- REINICIO DEL CHAT --------------############# No Terminado
# Se ejecuta si la chica dice que es menor de edad y vuelve a responder si la misma chica escribe de nuevo
@menu_router.message(F.text.lower().in_({"volver al menu", "volver al menú", "Volver al menú", "Volver al menu"}))
async def volver_menu_principal(message: Message, state: FSMContext):
    await asyncio.sleep(0.2)
    await message.answer(
        "Menú principal\n"
        "¿Qué deseas hacer hoy?",
        reply_markup=menu_principal()
    )
    await state.set_state(MenuStates.menu_principal)

###-------- Menu principal --------------###
@menu_router.message(MenuStates.menu_principal)
async def muestra_menu_principal(message: Message, state: FSMContext):
    texto = message.text.lower()
    if "Perfil y verificaciones" in texto or "perfil y verificaciones" in texto:
        await asyncio.sleep(0.2)
        await message.answer(
            "Perfil y verificaciones.\n"
            "Elige una opción y te explicaré todo paso a paso",
            reply_markup=menu_perfil_verificaciones()
        )
        await state.set_state(MenuStates.menu_perfil_verificaciones)
        
    elif "¿Cómo invito a una amiga?" in texto or "¿cómo invito a una amiga?" in texto or "Cómo invito a una amiga" in texto or "cómo invito a una amiga" in texto:
        await message.answer(
            "Ok señorita 🩵\n"
            "Quieres invitar nuevas amigas o traer chicas y ganar diamantes extras por eso?.\n\n"
            "Mira este pequeño video donde te explico cómo hacerlo."
        )
        video = FSInputFile(VIDEO_URL+"como-invitar-una-amiga.mp4")
        await message.bot.send_video(
            message.chat.id,
            video=video, width=720, height=1600, supports_streaming=True, request_timeout=120,
            caption="💎 ¿Como invitar a una chica nueva o amiga?",
            reply_markup=menu_principal()
        )
        await state.set_state(MenuStates.menu_principal)
        
    elif "Reglas de Sugo" in texto or "reglas de sugo" in texto or "Reglas de sugo" in texto or "Reglas Sugo" in texto or "Reglas sugo" in texto or "reglas sugo" in texto:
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
        await state.set_state(MenuStates.menu_principal)
        
    elif message.text == "Como Genero Dinero" or message.text == "Retiro De Dinero" or message.text == "Reglas de Sugo" or message.text == "Estadisticas" or message.text == "Tengo una duda":
        await asyncio.sleep(0.2)
        await message.answer(
            "Lo siento por el momento aún Sigo en Desarrollo.\n"
            "Pero tan pronto el líder me terminé de programar estaré aquí para ayudarte en todo lo que necesites ;) \n\n"
            "Puedes comunicarte con nuestro líder aqui @thecrazyagency",
            reply_markup=menu_principal()
        )
        await state.set_state(MenuStates.menu_principal)
        
###-------- Menu Perfil y Verificaciones --------------###
@menu_router.message(MenuStates.menu_perfil_verificaciones)
async def muestra_menu_perfil_verificaciones(message: Message, state: FSMContext):
    texto = message.text.lower()
    await asyncio.sleep(0.2)
    if "Añadir, Editar Perfil & Fotos" in texto or "añadir, editar perfil & fotos" in texto:
        await message.answer(
            "Ok señorita 🩵\n"
            "Quieres aprender a mejorar tu perfil.\n\n"
            "Mira este pequeño video donde te explico cómo configurar correctamente tu perfil."
        )
        video = FSInputFile(VIDEO_URL+"configurar-perfil.mp4")
        await message.bot.send_video(
            message.chat.id,
            video=video, width=720, height=1600, supports_streaming=True, request_timeout=120,
            caption="💎 Configuración de perfil SUGO",
            reply_markup=menu_perfil_verificaciones()
        )
        await state.set_state(MenuStates.menu_perfil_verificaciones)
        
    elif "Momentos (Ver / Publicar)" in texto or "momentos (ver / publicar)" in texto:
        await message.answer(
            "Ok señorita 🩵\n"
            "Quieres aprender a publicar y ver momentos.\n\n"
            "Mira este pequeño video donde te explico cómo ver momentos de los demas y como publicar los tuyos correctamente en tu perfil."
        )
        video = FSInputFile(VIDEO_URL+"gestion-momentos.mp4")
        await message.bot.send_video(
            message.chat.id,
            video=video, width=720, height=1600, supports_streaming=True, request_timeout=120,
            caption="💎 Gestionar momentos",
            reply_markup=menu_perfil_verificaciones()
        )
        await state.set_state(MenuStates.menu_perfil_verificaciones)
        
    elif "Verificaciones & Etiquetas" in texto or "verificaciones & etiquetas" in texto or "verificaciones y etiquetas" in texto:
        await message.answer(
            "Ok señorita 🩵\n"
            "Quieres activar tus verificaciones y saber sobre las etiquetas de sugo.\n\n"
            "Mira este pequeño video donde te explico cómo y que son estas etiquetas."
        )
        video = FSInputFile(VIDEO_URL+"verificaciones-y-etiquetas.mp4")
        await message.bot.send_video(
            message.chat.id,
            video=video, width=720, height=1600, supports_streaming=True, request_timeout=120,
            caption="💎 Verificaciones y Etiquetas",
            reply_markup=menu_perfil_verificaciones()
        )
        await state.set_state(MenuStates.menu_perfil_verificaciones)
        
    else:
        photo = FSInputFile(IMG_URL+"Menu-Telegram.png")
        await message.bot.send_photo(
            message.chat.id,
            photo=photo,
            caption="No entendí tu respuesta señorita 💎\n"
                    "Mira para elegir una Opcion abre el menu de opciones.\n\n",
                    reply_markup=menu_perfil_verificaciones()
        )

