def on_sound_loud():
    music.play(music.create_sound_expression(WaveShape.SINE,
            500,
            2793,
            255,
            0,
            50,
            SoundExpressionEffect.VIBRATO,
            InterpolationCurve.LINEAR),
        music.PlaybackMode.UNTIL_DONE)
input.on_sound(DetectedSound.LOUD, on_sound_loud)

def on_button_pressed_a():
    serwaLego.obroc270(serwaLego.PortSerwa.S1, 5)
    serwaLego.obroc270(serwaLego.PortSerwa.S2, 5)
input.on_button_pressed(Button.A, on_button_pressed_a)

def on_logo_pressed():
    serwaLego.steruj_przechylem360(serwaLego.PortSerwa.S8)
input.on_logo_event(TouchButtonEvent.PRESSED, on_logo_pressed)

def on_button_pressed_b():
    serwaLego.jedz_plynnie270(serwaLego.PortSerwa.S1, 0, serwaLego.TempoRuchu.WOLNO)
    serwaLego.jedz_plynnie270(serwaLego.PortSerwa.S2, 0, serwaLego.TempoRuchu.WOLNO)
input.on_button_pressed(Button.B, on_button_pressed_b)

def on_forever():
    pass
basic.forever(on_forever)
