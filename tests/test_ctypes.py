from unittest.mock import patch

import main


def test_click_release_calls_mouse_event():
    with patch("main.user32")as fake_user32:

        main.click_release()

        fake_user32.mouse_event.call_count == 2 #подменяем user32 и смотрим что вызовов 2 - нажатие - опускание 