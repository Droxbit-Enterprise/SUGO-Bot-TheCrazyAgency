import os
from dotenv import load_dotenv
load_dotenv()
DJANGO_TOKEN = os.getenv("DJANGO_TOKEN")
TOKEN = os.getenv("TOKEN")
GROUP_ID = int(os.getenv("GROUP_ID"))
TOPIC_SUGO = int(os.getenv("TOPIC_SUGO"))
TOPIC_SOPORTE = int(os.getenv("TOPIC_SOPORTE"))
URL_STATIC = os.getenv("URL_STATIC")
URL_MEDIA = os.getenv("URL_MEDIA")
BASE_URL = os.getenv("BASE_URL")
BOT_NAME = os.getenv("BOT_NAME")
ORIGIN_BOT = os.getenv("ORIGIN_BOT")
IMG_URL = "/home/webuser/apps/sugo-bot/media/img/"
VIDEO_URL = "/home/webuser/apps/sugo-bot/media/videos/"

GROUP_ID_ADMIN = int(os.getenv("GROUP_ID_ADMIN"))
TOPIC_ADMIN_INFO = int(os.getenv("TOPIC_ADMIN_INFO"))
TOPIC_ADMIN_RETIRO = int(os.getenv("TOPIC_ADMIN_RETIRO"))