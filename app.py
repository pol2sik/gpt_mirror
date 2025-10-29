from fasthtml.common import *
from monsterui.all import *

app, rt = fast_app(hdrs=Theme.blue.headers())  # обязательная строчка, не понимаю как работает, говорят что декоратор, отом разберусь что это.

@rt("/")   # описываем начальную страницу
def index():
    return Titled("Числовой чат",    # Описание типа страницы с заголовком
        Form(                        # Форма отправки данных Form()Input()Button()
            method="post",          # Отправка происходит без изменения url
            hx_post="/calc",        # Работать без перезагрузки страницы
            hx_target="#result",    # адрес отправки результата
            hx_swap="innerHTML"     # При повторном запросе пишем ответ вместо предыдущего
        )(
        Input(name="x", id="x", placeholder="Введите число"),
            Button("Отправить", type="submit", cls=ButtonT.primary)
        ),
        Div(id="result", cls="mt-4") # Адрес возврата, css отступы
    )

@rt("/calc", methods=["POST"])
async def calc(request):                           # надо использовать асинхронность из-за request.form, пока не очень понимаю что это
    form = await request.form()                    # Получаем словарь вида {имя: значение}
    x = form.get("x", "")                          # ← достаём значение

    try:
        n = int(x)
        return P(f"Результат: {n * 2}", cls=TextT.success) # Оборачиваем строку в параграф
    except:
        return P("Ошибка: нужно ввести число", cls=TextT.error)

serve()
