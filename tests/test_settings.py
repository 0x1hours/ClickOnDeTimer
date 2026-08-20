
def test_settings_has_required_keys():
    from main import SETTINGS

    assert "Timer" in SETTINGS
    assert "ButtonEvents" in SETTINGS

def test_timer_is_positive():
    from main import SETTINGS
    assert SETTINGS["Timer"]>0

def test_timer_is_number():
    from main import SETTINGS
    assert isinstance(SETTINGS["Timer"], int)