"""The cafe floor: shifts, tables and the waiter, the kitchen screen, delivery."""
from assistant.lesson import click, fill, lesson, look

TABLES = 'restaurant:waiter_tables'
ORDER = 'restaurant:waiter_order'
KDS = 'restaurant:kds'
DELIVERY = 'restaurant:delivery_dashboard'
SHIFT_PAGES = 'financial:dashboard|pos_view'

LESSONS = [
    # ── shift ──
    lesson('open-shift', 'فتح وردية', '''ابدأ الشيفت
        فتح شيفت جديد
        بداية اليوم
        افتح الدرج
        ابدأ الشغل''', 'financial:start_shift', [
        fill('@start_balance', 'عُدّ النقود الموجودة في الدرج (الفكة) واكتب المبلغ.', 'financial:start_shift'),
        click('فتح الدرج وبدء البيع', 'اضغط «فتح الدرج وبدء البيع».'),
    ], 'عُدّ النقود الموجودة في الدرج، واكتب المبلغ كرصيد بداية، ثم افتح الوردية. لا يمكن فتح وردية جديدة قبل إغلاق المفتوحة، ولا يمكن البيع من الكاشير بدون وردية مفتوحة.',
        see=('close-shift', 'x-report', 'fix-no-shift'), popular=75),

    lesson('close-shift', 'إغلاق الوردية', '''قفل الشيفت
        تقفيل اليوم
        تقفيل الدرج
        نهاية اليوم
        اسلم الشيفت
        اخلص الشغل''', SHIFT_PAGES, [
        click('>financial:close_shift', 'اضغط زر إغلاق الوردية.', SHIFT_PAGES, dynamic=True),
        fill('@actual_closing_balance', 'عُدّ النقود في الدرج واكتب المبلغ الذي وجدته فعلاً، حتى لو اختلف عن المتوقع.', 'financial:close_shift'),
        click('#openWithdrawModalBtn', 'اضغط «تأكيد الإغلاق».', dynamic=True),
        look('#accountsList', 'اختر الحساب الذي يُحوَّل إليه المبلغ، أو أبقِه في الدرج.', dynamic=True, optional=True),
        click('#confirmWithdrawBtn', 'اضغط «تأكيد الإغلاق والتحويل».', dynamic=True, optional=True,
              warn='لا يمكن إعادة فتح الوردية بعد إغلاقها.'),
    ], 'أنهِ كل الطلبات المفتوحة أولاً، ثم عُدّ النقود واكتب المبلغ الفعلي، واختر الحساب الذي يُحوَّل إليه المبلغ وأكّد. '
       'الفرق بين المتوقع والفعلي يُسجَّل كعجز أو زيادة ويظهر في سجل الورديات.',
        needs='financial:close_shift', see=('x-report', 'why-shortage'), popular=74),

    lesson('x-report', 'معرفة حساب الوردية دون إغلاقها', '''عملنا كام لحد دلوقتي
        المفروض يكون في الدرج كام
        تقرير الشيفت الحالي''', 'financial:shift_x_report', [
        look('طباعة', 'هذا التقرير يعرض مبيعات الوردية حتى الآن والمبلغ المتوقع في الدرج. يمكنك طباعته من هنا.', 'financial:shift_x_report', dynamic=True),
    ], 'افتح «تقرير الوردية (X)»: يعرض المبيعات بكل طريقة دفع والمصروفات والمبلغ المتوقع في الدرج، والوردية تبقى مفتوحة.', popular=15),

    # ── quick register at the till ──
    lesson('pos-quick', 'التسجيل السريع من الكاشير', '''تسجيل سريع
        بيع من غير طباعة
        بيع نقدي فوري
        سجل الطلب من غير مطبخ''', 'pos_view', [
        fill('#productSearch', 'ابحث عن الصنف أو امسح باركوده وأضفه للسلة.', 'pos_view'),
        click('!submitOrderQuick()', 'اضغط «تسجيل سريع».', warn='يُسجَّل البيع نقداً فوراً دون طباعة ودون إرسال للمطبخ.'),
    ], 'زر «تسجيل سريع» يسجّل الطلب كبيع نقدي فعلي في الحال، ويخصم من المخزون، بدون طباعة وبدون إرسال للمطبخ. يصلح لما يشتري الزبون شيئاً جاهزاً.',
        see=('sell',)),

    # ── tables and waiter ──
    lesson('waiter-order', 'تسجيل طلب على ترابيزة', '''طلب للترابيزة
        الزبون قاعد على ترابيزة
        اسجل اوردر ترابيزة
        الويتر ياخد طلب
        اضيف اصناف للترابيزة''', TABLES, [
        click('>restaurant:waiter_order', 'اضغط على الترابيزة التي جلس عليها الزبون.', TABLES, dynamic=True),
        look('!addItem(', 'اضغط على الأصناف التي طلبها فتُضاف للطلب. وللتعديل (حجم أو إضافات) ستظهر نافذة اختيار.', ORDER, dynamic=True),
        click('!sendToKitchen(', 'اضغط «إرسال للمطبخ» لتصل الأصناف إلى شاشة المطبخ.', ORDER, dynamic=True),
    ], 'من شاشة الترابيزات اضغط على الترابيزة، ثم اضغط الأصناف المطلوبة، ثم «إرسال للمطبخ». ويمكنك إضافة أصناف جديدة على نفس الترابيزة في أي وقت. '
       'وللطلب بدون ترابيزة (تيك أواي) استخدم زر الطلب بدون ترابيزة في أعلى الشاشة.',
        needs='restaurant:waiter_order', see=('pay-table', 'void-table-item', 'move-table'), popular=70),

    lesson('pay-table', 'محاسبة الترابيزة وإغلاق الشيك', '''الزبون عايز يحاسب
        اقفل شيك الترابيزة
        الترابيزة تدفع كاش
        الدفع بالفيزا للترابيزة
        قفل الحساب''', ORDER, [
        click('!closeCheck(', 'اختر طريقة الدفع: كاش أو فيزا أو إنستا باي أو محفظة أو آجل.', ORDER, dynamic=True),
        click('!freeTable(', 'بعد الدفع اضغط «تفريغ الترابيزة» لتصير جاهزة للزبون التالي.', dynamic=True, optional=True),
    ], 'افتح الترابيزة واضغط طريقة الدفع التي اختارها الزبون، فيُغلق الشيك ويُسجَّل البيع في الوردية المفتوحة. '
       'إذا اختار «آجل» فاربط العميل بالطلب أولاً من «إضافة عميل للطلب».',
        needs='restaurant:close_check', see=('split-table', 'waiter-order'), popular=60),

    lesson('split-table', 'تقسيم حساب الترابيزة', '''كل واحد يدفع حسابه على الترابيزة
        قسم الشيك
        نص الحساب كاش ونص فيزا
        تقسيم الفاتورة''', ORDER, [
        click('!splitOpen()', 'اضغط «تقسيم الحساب».', ORDER, dynamic=True),
        click('!splitSubmit(', 'حدّد الأصناف أو الكميات التي يدفعها كل شخص ثم أكّد.', dynamic=True),
    ], 'افتح الترابيزة واضغط «تقسيم الحساب»، وحدّد ما يدفعه كل شخص بطريقته، ثم أكّد. الباقي يبقى مفتوحاً على الترابيزة.',
        needs='restaurant:split_order_pay', see=('pay-table',)),

    lesson('move-table', 'نقل الطلب لترابيزة أخرى أو دمجه', '''الزبون غير ترابيزته
        انقل الاوردر لترابيزة تانية
        دمج ترابيزتين
        ضم طلبين''', ORDER, [
        click('!openMoveTableModal()', 'اضغط «نقل لترابيزة تانية».', ORDER, dynamic=True),
        look('!selectMoveTargetTable(', 'اختر الترابيزة التي سينتقل إليها الطلب.', dynamic=True),
        click('!confirmMoveTable(', 'إذا كانت عليها طلب آخر فسيُعرض عليك «دمج الطلبين» في طلب واحد.', dynamic=True),
    ], 'من داخل الترابيزة اضغط «نقل لترابيزة تانية» واختر الترابيزة الجديدة. إذا كان عليها طلب مفتوح يمكنك دمج الطلبين فيصير طلباً واحداً '
       'ويظهر الطلب القديم في السجل بعلامة «منقولة/مدموجة» ولا يُحسب إلغاءً.',
        needs='restaurant:move_order_table', see=('waiter-order',)),

    lesson('void-table-item', 'إلغاء صنف أو شيك كامل من ترابيزة', '''الزبون الغى صنف
        شيل صنف من الترابيزة
        الغاء الشيك
        ضفت اوردر غلط على الترابيزة''', ORDER, [
        click('!voidItem(', 'اضغط رمز الإلغاء أمام الصنف، واختر الكمية إن كانت أكثر من واحدة.', ORDER, dynamic=True),
        click('!voidCheck(', 'ولإلغاء الطلب كله اضغط «إلغاء الشيك» واكتب السبب.', ORDER, dynamic=True, optional=True),
    ], 'إلغاء صنف أُرسل للمطبخ يظهر لشاشة المطبخ حتى لا يحضّره الطاهي. اكتب السبب دائماً لأنه يظهر في سجل الإلغاءات.',
        needs='restaurant:void_order_item', see=('void-invoice',)),

    # ── kitchen ──
    lesson('kds-flow', 'متابعة الطلبات في شاشة المطبخ', '''شاشة المطبخ
        الطاهي يشوف الطلبات
        الطلب جاهز
        خلصت التحضير''', KDS, [
        look('#kdsGrid', 'تظهر هنا تذاكر الطلبات الواردة بالترتيب. ابدأ بالأقدم.', KDS),
        click('!setOrderStatus(', 'عند الانتهاء اضغط «تم التحضير» فيعرف الكاشير والويتر أن الطلب جاهز.', KDS, dynamic=True),
    ], 'الشاشة تتحدث تلقائياً بمجرد وصول طلب جديد. اضغط «تم التحضير» عند الانتهاء. إذا ظهر تنبيه إلغاء صنف فاضغط عليه لتأكيد أنك رأيته.',
        needs='restaurant:kds', see=('delivery-assign',)),

    # ── delivery ──
    lesson('delivery-assign', 'تعيين طيار لطلب دليفري', '''ابعت الطلب مع الطيار
        اختار الطيار
        تعيين طيار''', DELIVERY, [
        click('!openAssignModal(', 'اضغط «تعيين طيار» أمام الطلب.', DELIVERY, dynamic=True),
        fill('#assignDriverSelect', 'اختر الطيار.', DELIVERY),
        click('!confirmAssignDriver()', 'اضغط «تعيين وطباعة».', DELIVERY),
    ], 'اضغط «تعيين طيار» أمام الطلب واختر الطيار ثم «تعيين وطباعة»، فتُطبع ورقة التوصيل ويُسجَّل الطلب على عهدته.',
        needs='restaurant:assign_driver', see=('delivery-settle',)),

    lesson('delivery-settle', 'تسليم طلب الدليفري وتسوية حساب الطيار', '''الطيار رجع
        اقفل حساب الطيار
        تم تسليم الاوردر
        حساب الطيار''', DELIVERY, [
        click('!openSettleModal(', 'اضغط «تسليم» أمام الطلب بعد عودة الطيار.', DELIVERY, dynamic=True),
        fill('#settleDeliveryCost', 'اكتب أجرة التوصيل إن وجدت.', DELIVERY, optional=True),
        click('!confirmSettleOrder()', 'اضغط «تم التسليم».', DELIVERY),
    ], 'بعد عودة الطيار اضغط «تسليم» أمام الطلب، وأكّد المبلغ وأجرة التوصيل. وما على الطيار من فلوس تراه في بطاقته، ويمكنك تسديده كله أو جزءاً منه.',
        needs='restaurant:driver_return_settle', see=('delivery-assign',)),
]
