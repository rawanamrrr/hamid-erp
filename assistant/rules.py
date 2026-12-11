"""The simple, important questions, understood by what is wanted rather than by likeness.

«ازود قهوة على حساب الشخص» and «احط طلب للزبون» share no word, yet both are: ADD + CAFE +
PERSON. Each word is given its idea (IDEAS); a RULE names the ideas that must be there
(`A/B` either one, `!A` must not be there, `?A` may be there). The first rule that fits wins,
so the particular ones stand above the general ones; `~` after the keys means the words can be
meant in either way, so both are offered.

A question that also speaks of something the rule does not know is not answered outright:
the rule's entry is then only offered first.
"""
from functools import lru_cache

from .text import STOP, near, negated, normalize

IDEAS = '''
ADD: كتبت اربط ازود زود يزود نزود تزويد زودلي اضيف ضيف ضيفلي يضيف نضيف اضافه اضفت ضفت بتتضاف تتضاف يتضاف احط حط حطيت نحط انزل نزل ننزل اسجل سجل سجلي تسجيل يسجل ابعت اركب
NEW: جديد جديده جداد
BEGIN_FOR: اعمله اعمل اعملي نعمل عمل
REMOVE: حزف احزف اشيل شيل شيلي نشيل يشيل يتشال امسح مسح يمسح احذف حذف يحذف الغي يلغي الغاء لغي لغت كنسل ازاله
WRONG: غلط بالغلط غلطت خطا
CHANGE: اغير غير يغير تغيير اعدل عدل تعديل يعدل ابدل بدل اتغير اتغيرت اصلح اظبط
WHO: مين
TOGETHER: لوحده لوحدهم لوحدها
SEE: اشوف شوف نشوف اعرض عرض اعرف فين وين منين ادور الاقي قايمه تقرير وريني
PLACE: كافيه
CAFE: لبن بن سكر كافيه كافيهات كافتيريا مشروب مشروبات مشاريب اكل اكله اكلات قهوه شاي عصير نسكافيه كابتشينو لاتيه مياه ميه كيك كيكه ساندوتش سندوتش اسبريسو نسكافه بيبسي موكا كولا برجر بيتزا توست حلويات مشروبه اندومي كرواسون شيبسي
SOFT: ادي اديله شويه صافي القديمه قديمه قديم معايا معاه كلمه كلمة اللي فات اطلع طلع اتضاف ليست دول لسه المفروض احدد المحل كله كلها نص ربع بكره بعدين اتنين تلاته عند بيه فيها جنيه اكتب اكتبها اجيب رصيد كهربا كهربه نظافه ايجار غاز صيانه زاد زادت حاجات عندي يومي 
STATEMENT: كشف
GROUP_ALL: ناس
THING: حاجه حاجات
ORDER: طلب طلبات طلبيه اوردر اوردرات طلباته
ITEM: صنف اصناف منتج منتجات
MENU: منيو
PERSON: شخص اشخاص زبون زبونه زباين عميل عميله عملاء زاير زوار ضيف راجل بنت واحد واحده حد ناس طالب طالبه
SITTING: ترابيزه طاوله قاعد قاعده قاعدين جوه موجود موجودين
MORE_PEOPLE: صاحبهم صاحبه فرد افراد مجموعه انضم
SESSION: جلسه جلسات
BILL: فاتوره فواتير فاتورته
ACCOUNT: حساب حسابه حسابها حسابات
SETTLE: احاسب يحاسب نحاسب حاسب احسب محاسبه
END: اقفل قفل يقفل نقفل انهي ينهي انهاء اخلص اغلق اغلاق تقفيل
OPEN: افتح فتح يفتح نفتح افتحله
START: اشغل يشغل تشغيل ابدا يبدا بدا ابداله بدايه
COME: جه جت جاي جايه وصل وصلت داخل داخله
ENTER: ادخل دخول ادخال دخل يدخل دخلت
LEAVE: ماشي ماشيه يمشي هيمشي مشي خارج خروج
SIT: يقعد تقعد اقعد قعد يقعدوا
TIME: وقت الوقت عداد مده
HOURS: ساعات
HOUR: ساعه ساعات
EXTEND: يطول اطول امد مد تمديد يمد
STOP_IT: اوقف وقف ايقاف يوقف
MOVE: حول يحول انقل نقل ينقل يتنقل
ROOM: غرفه غرف اوضه اوض قاعه قاعات روم مكان
FREE: فاضي فاضيه فاضيين
SPLIT: اقسم تقسيم نقسم يقسم
BOOK: احجز حجز حجوزات يحجز حاجز حاجزين حجزه نحجز
DATE: ميعاد معاد موعد
SUB: اشتراك اشتراكات اشتراكه يشترك اشترك مشترك مشتركين باقه باقات باقته
RENEW: اجدد تجديد يجدد جدد اجدده
LEFT: باقي فاضل متبقي هيخلص يخلص خلص خلصت انتهي
PRICE: سعر اسعار تسعيره
SHIFT: وريده شفت شيفت ورديه ورديات شيفتات
DRAWER: درج
SAFE: خزنه خزينه
MONEY: فلوس مبلغ فلوسه كاش
INCOME: بعت جبنا اتباع حققنا جبنا_فلوس ايراد ايرادات ايرادنا مبيعات دخلي دخلنا دخلها حصيله حصلنا لمينا بعنا بيعنا عملنا عملت جابلنا جابت
PROFIT: ربح ارباح ارباحي مكسب مكاسب كسبت كسبنا كسب بيكسب نكسب
TODAY: النهارده النهاره انهارده نهارده النهاردا اليوم امبارح يومي
PERIOD: شهر اسبوع سنه شهور
COUNT: كام كم اجمالي مجموع قدايه
SPENT: مصروف مصاريف مصروفات صرفت صرفنا
PAID: دفعت دفعنا اشتريت اشترينا جبت جبنا
PAY: ادفع يدفع دفع اسدد يسدد سداد تسديد
DEBT: دين ديون مديون مديونين مديونيه مديونيات
OWES: عليه عليها عليهم
CUSTOMER_COUNT: كامعميل
CUSTOMERS: عملاء زباين زبائن عملا
PHONE: رقم تليفون نمره موبايل
NAME: اسم
LOGO: لوجو شعار
DATA: بيانات شغل شغلي داتا
KEEP: احفظ حفظ يحفظ
BACKUP: نسخه احتياطيه باكاب باك
PRINT: اطبع طباعه يطبع
PRINTER: طابعه برنتر
GIVEBACK: ارجع يرجع رد ارجاع مرتجع
DISCOUNT: خصم تخفيض
QUANTITY: كميه مخزون بضاعه مخزن ستوك
LOW: ناقص نواقص الناقص
SELL: ابيع نبيع بيع
CASHIER: كاشير
USE: استخدم استخدام استعمل اشتغل
MOST: اكتر احسن اكثر افضل اعلي
SOLD: بيتباع بتتباع اتباع مبيعا مبيع
EMPLOYEE: موظف موظفه موظفين
USER: يوزر مستخدم اكونت
RIGHTS: صلاحيه صلاحيات
FORBID: امنع منع بلاك بلوك
SALARY: مرتب مرتبات راتب رواتب اقبض قبض
PASSWORD: باسورد سر السري مرور
INTERNET: نت واي فاي وايفاي واي_فاي انترنت wifi
CODE: كود
TAKE: اسحب سحب خدت اخدت
MYSELF: لنفسي نفسي ليا لصاحب المالك
VISITS: زيارات زياره تاريخ مره مرات
COST: مورد موردين تاجر تاجرين شراء تكلفه ضريبه عربون وصفه جرد ارضيه
'''

# Who or how, not what: never stands in the way.
NEUTRAL = {'PERSON', 'SEE', 'COUNT', 'ADD', 'NEW', 'COME', 'SITTING', 'MONEY', 'ACCOUNT', 'WRONG', 'START', 'OPEN', 'WHO', 'THING', 'SOFT', 'GROUP_ALL', 'HOURS', 'BEGIN_FOR'}

RULES = '''
change-password | CHANGE PASSWORD !EMPLOYEE !INTERNET !PERSON
backup | BACKUP KEEP/ADD/TAKE/BACKUP !GIVEBACK !BILL !PRINT !OPEN !LOW
printer | CHANGE/ADD PRINTER
add-user | ADD/OPEN/NEW EMPLOYEE/USER/CASHIER !SALARY !BILL !CAFE !ITEM !SHIFT !DISCOUNT !BOOK !TODAY
pay-salary | SALARY PAY !DEBT
sell | SELL CAFE !COUNT !PRICE !SEE !WRONG !SUB !REMOVE ?LEAVE
sell | USE CASHIER
open-shift | OPEN/START SHIFT !END
close-shift | END SHIFT
'''


@lru_cache(maxsize=1)
def _lexicon():
    words = {}
    for line in IDEAS.strip().splitlines():
        idea, rest = line.split(':')
        for w in rest.split():
            words.setdefault(normalize(w), set()).add(idea)
    return words


@lru_cache(maxsize=1)
def _rules():
    out = []
    for line in RULES.strip().splitlines():
        keys, parts = line.split('|')
        need, never, may = [], set(), set()
        for p in parts.split():
            if p[0] == '!':
                never.add(p[1:])
            elif p[0] == '?':
                may.add(p[1:])
            else:
                need.append(frozenset(p.split('/')))
        # An idea that is asked for elsewhere in the rule is not forbidden by it.
        out.append((tuple(keys.split()), tuple(need), frozenset(never), frozenset(may)))
    return out


_FRONT = ('وال', 'فال', 'بال', 'كال', 'هال', 'لل', 'ال', 'و', 'ف', 'ب', 'ل', 'ه', 'ع')
_BACK = ('لهم', 'له', 'لها', 'لي', 'هم', 'ها', 'نا', 'ه', 'ي', 'ك')


def _forms(w):
    """The word, then the word with what is joined to it taken off."""
    yield w
    heads = [w] + [w[len(p):] for p in _FRONT if w.startswith(p) and len(w) - len(p) >= 2]
    yield from heads[1:]
    for h in heads:
        for s in _BACK:
            if h.endswith(s) and len(h) - len(s) >= 3:
                yield h[:-len(s)]
                yield h[:-len(s)] + 'ه'
        if h.endswith('تين') and len(h) >= 6:       # «قهوتين» two of them
            yield h[:-3] + 'ه'


def _ideas_of(word, known_word):
    words = _lexicon()
    for f in _forms(word):
        if f in words:
            return words[f]
    if word in STOP or any(f in STOP for f in _forms(word)):
        return set()
    if len(word) >= 5 and word.isalpha() and not known_word(word):       # one slip of the finger
        for f in list(_forms(word))[:3]:
            for known, ideas in words.items():
                if len(known) >= 5 and near(f, known) and abs(len(f) - len(known)) <= 1:
                    return ideas
    return None


# These ask for a reason, a meaning or a cure: not for the rules.
_OTHER = {normalize(w) for w in '''ليه لماذا ليش يعني معني معناها الفرق فرق رساله مشكله بيقولي بيقول مش مو مرفوض رافض بيتحسب
 بتتحسب يتحسب تتحسب اتحسب لو نسيت نسي'''.split()}


def read(raw, known_word):
    """(ideas in the question, how much of it is left unexplained), or (None, 0). A word the
    catalogue knows as something else weighs double: it is likely the point of the question."""
    text = ' ' + normalize(raw) + ' '
    text = text.replace(' قد ايه ', ' قدايه ').replace(' واي فاي ', ' وايفاي ').replace(' الواي فاي ', ' وايفاي ')
    text = text.replace(' كام عميل ', ' كامعميل ').replace(' كام زبون ', ' كامعميل ')
    words = text.split()
    if set(words) & _OTHER or any(negated(w) for w in words):
        return None, 0
    ideas, unknown = [], 0
    for w in words:
        got = _ideas_of(w, known_word)
        if got is None:
            unknown += 2 if known_word(w) else 1
        else:
            ideas.append(got)
    return ideas, unknown


def match(raw, known_word=lambda w: False):
    """(keys, sure): the entries that answer it, the best first, and whether nothing in the
    question was left unexplained. (None, False) when no rule speaks of it."""
    ideas, unknown = read(raw, known_word)
    if not ideas:
        return None, False
    here = set().union(*ideas)
    for keys, need, never, may in _rules():
        asked = frozenset().union(*need)
        if (here & never) - asked or not all(here & n for n in need):
            continue
        extra = here - asked - may - NEUTRAL
        return tuple(k for k in keys if k != '~'), '~' not in keys and unknown + len(extra) <= (1 if len(need) > 1 else 0)
    return None, False
