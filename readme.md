# ClickOnDeTimer
![Демо](screenshots/demo.gif)
<span style="color: pink">Простой кликер. Нажимает по дефолту на правую кнопку мыши по таймеру. С оверлеем-таймером на экране.</span>

## Зачем

Если вы чел с ноутом, у вас может иногда не работать кнопки на тачпаде, и мышки под ручками быть не может - вот собсна решение

## Возможности

- Настраиваемый интервал между кликами
- Оверлей с отсчётом секунд поверх всех окон
- Прозрачное окно без рамки
- Правая кнопка мыши через ctypes

## Установка

```bash
git clone https://github.com/твой-ник/ClickOnDeTimer.git
cd ClickOnDeTimer
python -m venv .venv
.venv\Scripts\activate
pip install -r req.txt