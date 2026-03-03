#from transliterate import translit
import cyrtranslit as mycyr

def convert(textFrom : object, textTo: object):
    strCur = textFrom.getText()
    print(len(strCur))
    #cyrillic_text = translit(strCur, "ru")

    # y' ya yo yu shh cz ' '' e' > ы я ё ю щ ц ь ъ э
    cyrillic_text = mycyr.to_cyrillic(strCur, "ru")
    textTo.setText(cyrillic_text)

def clear(testarea: object):
    testarea.clear()