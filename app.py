from fasthtml.common import *
from monsterui.all import *
from openai import OpenAI
import os
from dotenv import load_dotenv

# Магия работы с secretkey
load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# Магия работы с monster, пока магичесткая строчка, докуметация сказала что надо знать слово декоратор
app, rt = fast_app(hdrs=Theme.blue.headers())

# Описываем начальную страницу
@rt("/")
def index():          # Имя функции критически не важно, но так принято
    return Titled("GPT Чат",    # Стандартный тип Monster -- страница с заголовком
        Form(                   # Конструкция Form(Input()Button()). Обертка тега <form>, сбора информации работающего по кнопке
            Input(name="x", id="x", placeholder="Введите сообщение"),    # name -- дает имя переменной на сервере, id -- помогает работать в ui, пока не надо
            Button("Отправить", type="submit", cls=ButtonT.primary), # Описание кнопки из типов бывает еще reset, cls -- css стиль, бывают первостепенные, второстепенные и опасные
            method="post", # Бывает еще GET, менять или не менять url после запроса
            hx_post="/ask", # В кавычках -- путь, по которому в коде будем искать продолжение. post -- отправка, get -- получение, put -- замена итд.
            hx_target="#result", #Создает переменную result куда придет ответ
            hx_swap="innerHTML" # Выводить ответ вместо предыдущего, можно до, можно после
        ),
        Div(id="result", cls="mt-4") # Берет текст из id и оборачивает его в css стиль из второй переменной
    )

@rt("/ask", methods=["POST"])
async def ask(request):         # Асинхронность из-за получения формы. Асинхронность понимаю на уровне идеи, видимо.
    form = await request.form() # Получаем ответ на сервер в формате словаря
    x = form.get("x", "")

    # Запрос к GPT
    reply = client.chat.completions.create( # Структура ответа, много чего хранит, например лист ответов -- choices
        model="gpt-4o-mini",  # Надеюсь, что не вылезу за предел бесплатных запросов
        messages=[ {"role": "user", "content": x} ]
    )

    # Берём ответ модели
    answer_text = reply.choices[0].message.content
    return P(answer_text, cls=TextT.success)

# Запуск сервера
serve()
