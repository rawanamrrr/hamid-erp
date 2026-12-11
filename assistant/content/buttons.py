"""Names of buttons that belong to an explanation: key | what is written on the button ; …
OWN holds the few buttons that deserve an answer of their own."""
from assistant.lesson import fact

from .more_words import read

BUTTONS = '''
open-shift | فتح وردية ; بدء شيفت جديد ; فتح الوردية
close-shift | إغلاق وردية ; إغلاق الوردية ; تأكيد الإغلاق
add-customer | إضافة عميل جديد ; إضافة عميل
refund | تأكيد الإرجاع
'''

OWN = ''


def own():
    for line in OWN.strip().splitlines():
        key, title, called, page, text = (x.strip() for x in line.split('|', 4))
        yield fact('btn:' + key, title, [n.strip() for n in called.split(' ; ')], text, page)


def names():
    """{entry key: what its buttons say}"""
    return read(BUTTONS)
