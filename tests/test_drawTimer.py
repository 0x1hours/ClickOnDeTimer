


def test_timer_overlay_create_window():
    from tkinter_module.drawTimer import TimerOverlay
    timer = TimerOverlay(12, positioning="CENTER_RIGHT")
    assert timer.root is not None
    assert timer.seconds == 12
    assert timer.seconds_left == 12

    timer.forTestDestroyWindow()

def test_timer_update_time_changes_label():
    from tkinter_module.drawTimer import TimerOverlay

    t = TimerOverlay(13, "CENTER_LEFT")

    CountSeconds = lambda second: print(second)

    t.run(CountSeconds, t.seconds_left)