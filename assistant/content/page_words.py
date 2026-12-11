"""Every screen and every rule, called by the different names people give it: key | name ; name."""
from .more_words import read

PAGE_WORDS = '''
page:dashboard | الشاشة الاولى ; الصفحة الاولى في السيستم ; داش بورد ; الهوم ; نظرة عامة على المكان ; ملخص الشغل كله
page:pos_view | شاشة البيع ; الكاشير ; pos ; شاشة الكافيه ; صفحة البيع السريع ; ماكينة الكاشير ; فين اعمل اوردر
page:order_list | قايمة الفواتير ; ارشيف الفواتير ; فواتير البيع ; الايصالات القديمة ; دفتر الفواتير ; فين الفواتير
page:restaurant:waiter_tables | شاشة الترابيزات ; خريطة الترابيزات ; شاشة الويتر ; الترابيزات الفاضية ; صفحة الصالة ; فين الترابيزات ; الترابيزات المشغولة ; حجز ترابيزة
page:restaurant:waiter_order | شاشة طلب الترابيزة ; صفحة الشيك ; تفاصيل الاوردر بتاع الترابيزة ; شاشة الاصناف للويتر
page:restaurant:waiter_order_no_table | طلب من غير ترابيزة ; تيك اواي للويتر ; اوردر بدون ترابيزة
page:restaurant:cashier_dashboard | الطلبات الجاية للكاشير ; شاشة الطلبات الواردة ; طلبات جاهزة للتسليم ; متابعة حالة الاوردرات ; الطلبات الواردة
page:restaurant:kds | شاشة المطبخ ; طلبات المطبخ ; kitchen ; الاوردرات في المطبخ ; شاشة الشيف ; كيتشن ; فين طلبات الشيف
page:restaurant:delivery_dashboard | شاشة الدليفري ; طلبات التوصيل ; الطيارين ; فين الدليفري ; اوردرات الدليفري ; دليفري
page:restaurant:custody_list | عهد الطيارين ; فلوس مع الطيارين ; عهدة الدليفري
page:restaurant:driver_owed_report | تقرير مستحقات الطيارين ; كام على الطيارين ; مديونية الدليفري
page:restaurant:reconciliation_report | مطابقة المطعم ; تسوية الطلبات ; تقرير المطابقة
page:restaurant:waiter_sales_report | تقرير الويتر ; مبيعات الويتر ; كل ويتر باع بكام ; اداء الويتر ; اكتر ويتر بيبيع ; تقرير الويترات
page:restaurant:waiter_sales_detail | تفاصيل مبيعات ويتر ; مبيعات ويتر معين ; ويتر باع ايه
page:restaurant:waiter_orders_detail | طلبات الويتر ; فواتير ويتر معين ; اوردرات ويتر
page:restaurant:setup | اعداد الترابيزات ; تعريف الترابيزات ; ضيف ترابيزة جديدة ; اعدادات المطعم ; عدد الترابيزات
page:restaurant:category_sales_report | مبيعات الاقسام ; اكتر قسم بيتباع ; تقرير الاقسام
page:restaurant:product_sales_report | مبيعات الاصناف ; اكتر صنف بيتباع ; تقرير المنتجات اللي اتباعت ; ايه الاكتر مبيعا
page:restaurant:menu_recipe_list | وصفات المنيو ; مكونات الاصناف ; الريسيبي ; تكلفة الصنف
page:restaurant:modifier_group_list | الاضافات ; اضافات الاصناف ; مجموعات الاضافات ; اضافة جبنة ; خيارات الصنف
'''


def more():
    return read(PAGE_WORDS)
