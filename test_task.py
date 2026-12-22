from task import encode_text


def test_hello():
    assert encode_text('HELLO') == '.... . .-.. .-.. ---'


def test_sos():
    assert encode_text('SOS HELP') == '... --- ...\n.... . .-.. .--.'


def test_lowercase():
    assert encode_text('hello') == '.... . .-.. .-.. ---'


def test_numbers():
    assert encode_text('123') == '.---- ..--- ...--'


def test_two_words():
    assert encode_text('HI OK') == '.... ..\n--- -.-'


def test_unknown_symbol():
    assert encode_text('HELLO@') is None
