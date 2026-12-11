"""Questions the way the cafe staff really put them, in words nobody wrote down: the
assistant must offer the right explanation first (or answer it outright)."""
import json

from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from .test_content import open_for_business

# question -> the entry that must be answered, or offered among the choices
CASES = '''
ازاي اسجل اوردر لترابيزة | waiter-order
الزبون قاعد عايز ياكل اعمله ايه | waiter-order
عايز ابعت الطلب للمطبخ | waiter-order
ابعت الاوردر للشيف | waiter-order
عايز احاسب الترابيزة رقم 4 | pay-table
اقفل الشيك كاش | pay-table
الزبون هيدفع فيزا ماشي | pay-table
افضي الترابيزة بعد ما يمشي | pay-table
الاتنين عايزين كل واحد يدفع لوحده | split-table
قسم الفاتورة نص ونص | split-table
الزبون عايز يقعد ترابيزة تانية | move-table
عايز ادمج ترابيزتين | move-table
انقل اوردر لترابيزة 7 | move-table
الغي صنف ضفته غلط على الترابيزة | void-table-item
الزبون غير رايه والغى الاكل | void-table-item
الاكل خلص عايز اقول للويتر | kds-flow
الشيف عايز يشوف الاوردرات | kds-flow
الطلبات مش بتوصل للمطبخ | kds-flow
عايز اخلي طيار يوصل الاوردر | delivery-assign
اختار الطيار للطلب | delivery-assign
الطيار رجع وعايز اقفل حسابه | delivery-settle
كام الطيار مدين لي | delivery-settle
عايز ابدأ اليوم وافتح الدرج | open-shift
السيستم مش راضي يبيع بيقولي مفيش وردية | fix-no-shift
عايز اقفل اليوم وانزل | close-shift
اعد الفلوس واسلم الدرج | close-shift
عايز اسجل بيع فوري من غير طباعة | pos-quick
البيع السريع بيعمل ايه | pos-quick
فين شاشة المطبخ | page:restaurant:kds
فين شاشة الدليفري | page:restaurant:delivery_dashboard
فين خريطة الترابيزات | page:restaurant:waiter_tables
تقرير مبيعات كل ويتر | page:restaurant:waiter_sales_report
اكتر صنف بيتباع | page:restaurant:product_sales_report
'''


class CafePhraseTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.owner = open_for_business(User.objects.create_superuser('cafe_owner', password='x'))

    def test_the_way_cafe_staff_ask(self):
        self.client.force_login(self.owner)
        wrong = []
        for line in CASES.strip().splitlines():
            q, key = (x.strip() for x in line.split('|'))
            d = self.client.post(reverse('assistant:ask'), json.dumps({'text': q}), content_type='application/json').json()
            got = [d['entry']['key']] if 'entry' in d else [i['key'] for i in d.get('items', [])]
            if key not in got[:3]:
                wrong.append('%s -> wanted %s, got %s' % (q, key, got[:3]))
        self.assertFalse(wrong, '\n' + '\n'.join(wrong))
