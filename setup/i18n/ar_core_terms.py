# -*- coding: utf-8 -*-
"""Arabic for the terms Odoo's own ar/ar_001 catalogues leave empty.

Our 34 modules are covered by ``build_ar.py`` and the vendor module by
``vendor_code_ar.py``. This file is the third layer: action titles, model
descriptions and field labels belonging to **core and Enterprise addons**,
where upstream's ``ar.po`` ships the entry with an empty ``msgstr``.

Core addons are never edited, and a translation for somebody else's records
is not ours to package, so ``translate_core_terms.py`` writes these onto the
records in the ``ar_001`` context - the same method
``translate_core_menus.py`` already uses for menus.

Only terms upstream genuinely lacks live here. ``translate_core_terms.py``
prefers, in order: Odoo's own ``ar*.po`` (so a term reads the word upstream
chose), then ``ar_terms.py`` (so it reads the word the rest of our system
uses), and only then this file.

``SKIP`` holds terms that stay Latin on purpose: e-invoicing standard names
and technical identifiers. An identifier is not a phrase, and translating
``UBL 2.1`` would be inventing a name nobody searches for.
"""

# Standards, formats and raw identifiers - deliberately left as they are.
SKIP = {
    "A-NZ BIS Billing 3.0",
    "BIS3 DE (XRechnung)",
    "E-FFF (BE)",
    "Factur-x/ZUGFeRD CII 2.2.0",
    "Purchase UBL BIS Ordering 3.5",
    "SG BIS Billing 3.0",
    "SI-UBL 2.0 (NLCIUS)",
    "Sale BIS Ordering 3.5",
    "UBL 2.0",
    "UBL 2.1",
    "UBL BIS Billing 3.0.12",
    "UBL CEN-EN16931",
    "UBL PINT",
    "UBL PINT-EU Layer",
    "hr.mixin",
    # Technology names: the acronym is already how it is written in Arabic.
    "Html",
    "Qweb",
    "SSL/TLS",
    "Sql",
}

ACTIONS = {
    "Activities to Assign": "أنشطة بانتظار التعيين",
    "Add to batch": "إضافة إلى دفعة",
    "Add: Move Lines": "إضافة: بنود الحركة",
    "All Delivery Providers": "كل مزوّدي التوصيل",
    "Apply Schedule Upgrades": "تطبيق الترقيات المجدولة",
    "Asset Variants": "متغيّرات الأصل",
    "Assistant Rules": "قواعد المساعد",
    "Batch Transfers": "التحويلات المجمّعة",
    "Bills To Receive": "فواتير منتظرة",
    "Calendars": "التقاويم",
    "Cashflow Analysis": "تحليل التدفق النقدي",
    "Company Holidays": "عطلات الشركة",
    "Configure Payslip Layout": "تهيئة تنسيق قسيمة الراتب",
    "Contract Types": "أنواع العقود",
    "Create a Project Template": "إنشاء قالب مشروع",
    "Depreciation Models": "نماذج الإهلاك",
    "Detailed Moves": "الحركات التفصيلية",
    "Employee Types": "أنواع الموظفين",
    "Expense Products": "بنود النفقات",
    "Export Time Entries": "تصدير قيود الوقت",
    "Forecast Margins": "الهوامش المتوقعة",
    "Generate Multiple Payslip Adjustments": "توليد تسويات قسائم رواتب متعددة",
    "In-App Purchase Accounts": "حسابات الشراء داخل التطبيق",
    "Invoice Reminders": "تذكيرات الفواتير",
    "Leaves to Defer": "إجازات للترحيل",
    "Maintenance Planning": "تخطيط الصيانة",
    "Matching Rules": "قواعد المطابقة",
    "Material Resources": "الموارد المادية",
    "New Employee Records": "سجلات الموظفين الجديدة",
    "OAuth Clients": "عملاء OAuth",
    "Org Chart": "الهيكل التنظيمي",
    "Pay Structures": "هياكل الأجور",
    "Payroll Warnings": "تنبيهات الرواتب",
    "Payslip Adjustment": "تسوية قسيمة الراتب",
    "Payslip Adjustments": "تسويات قسائم الرواتب",
    "Premium Pay": "الأجر الإضافي",
    "Preview of Journal Entry": "معاينة قيد اليومية",
    "Report Actions": "إجراءات التقارير",
    "Return Reasons": "أسباب الإرجاع",
    "Rounding Methods": "طرق التقريب",
    "Salary Increase": "زيادة الراتب",
    "Scopes": "النطاقات",
    "Send by mail": "إرسال بالبريد",
    "Services & Material": "الخدمات والمواد",
    "Set Location": "تحديد الموقع",
    "Set Schedule": "تحديد الجدول",
    "Share links": "روابط المشاركة",
    "Stock Moves (deliveries)": "حركات المخزون (التسليمات)",
    "Stock Moves (receipts)": "حركات المخزون (الاستلامات)",
    "Stock by Location": "المخزون حسب الموقع",
    "Suggest Min-Max": "اقتراح الحد الأدنى والأقصى",
    "System Notifications": "تنبيهات النظام",
    "Time Off Per Employee Analysis": "تحليل الإجازات لكل موظف",
    "Time Off to Defer": "إجازات للترحيل",
    "Time Rules": "قواعد الوقت",
    "Time Types": "أنواع الوقت",
    "Time by Stage": "الوقت حسب المرحلة",
    "Untrusted Bank Accounts": "حسابات بنكية غير موثوقة",
    "Updates": "التحديثات",
    "User Sessions": "جلسات المستخدمين",
    "User-defined Dashboard Filters": "مرشحات لوحات البيانات",
    "Who should be linked to this new Quotation?": "بمن تُربط عرض السعر الجديد هذا؟",
}

MODELS = {
    "AI Embedding Mixin": "خليط التضمين الذكي",
    "AI Web Page": "صفحة ويب للذكاء الاصطناعي",
    "AI Web Scraper Batch": "دفعة استخراج صفحات الويب",
    "AI model configurations (Default Prompt) for text drafting.":
        "تهيئات نموذج الذكاء الاصطناعي (الموجّه الافتراضي) لصياغة النصوص.",
    "Account Return Audit Cycle": "دورة تدقيق الإقرار المحاسبي",
    "Account Select Account Line": "بند اختيار الحساب",
    "ActivityWatch Browser URL Rule": "قاعدة روابط المتصفح في ActivityWatch",
    "Asset Variant": "متغيّر الأصل",
    "Attachment Selection": "اختيار المرفقات",
    "Bank Account Clearing Number Label": "تسمية رقم المقاصة للحساب البنكي",
    "Bank Reconciliation Auto Reconcile Wizard": "معالج التسوية البنكية التلقائية",
    "Base Label Report": "تقرير الملصق الأساسي",
    "Batch Transfer Line": "بند التحويل المجمّع",
    "CRM IAP Lead Industry Division": "قسم صناعة العميل المحتمل",
    "Calendar Event Archive Or Unlink Wizard": "معالج أرشفة أو حذف حدث التقويم",
    "Calendar Event Multi Archive Or Unlink Wizard": "معالج أرشفة أو حذف عدة أحداث تقويم",
    "Calendar User Manager": "مدير مستخدمي التقويم",
    "Cash Flow Indirect Report Custom Handler": "معالج تقرير التدفق النقدي غير المباشر",
    "Configuration Wizard": "معالج التهيئة",
    "Contract Benefit Type": "نوع ميزة العقد",
    "Create New Employee Version Wizard": "معالج إنشاء نسخة موظف جديدة",
    "Customer Product Reference": "مرجع المنتج عند العميل",
    "Dashboard Favorite Filter": "مرشح لوحة البيانات المفضل",
    "Default action prompt that can be attached to AI UI rules for quick access by the user.":
        "الموجّه الافتراضي للإجراء، يُربط بقواعد واجهة الذكاء الاصطناعي ليصل إليه المستخدم سريعًا.",
    "Digest Tip": "نصيحة الملخص الدوري",
    "Discussion Category": "فئة المناقشة",
    "Document Follower": "متابع المستند",
    "Employee Departure": "مغادرة الموظف",
    "Employee Location": "موقع الموظف",
    "Expense Product Limit by Job Position": "حد بند النفقات حسب الوظيفة",
    "Export Work Entries": "تصدير قيود العمل",
    "Generate payslip adjustments for multiple employees":
        "توليد تسويات قسائم الرواتب لعدة موظفين",
    "Group Functional": "المجموعة الوظيفية",
    "HR Payroll Set Schedule Wizard": "معالج تحديد جدول الرواتب",
    "HTTP Routing": "توجيه HTTP",
    "IAP Service Pack": "حزمة خدمات الشراء داخل التطبيق",
    "Interco Comparison Report Custom Handler": "معالج تقرير المقارنة بين الشركات",
    "Inventory Route": "مسار المخزون",
    "Label Dymo Report": "تقرير ملصق Dymo",
    "Label PDF Report": "تقرير ملصق PDF",
    "Label ZPL Report": "تقرير ملصق ZPL",
    "Leave Display Name Mixin": "خليط اسم الإجازة المعروض",
    "MCP Request Dispatcher": "موزّع طلبات MCP",
    "Mail Bot": "روبوت البريد",
    "Mail Track Mixin": "خليط تتبّع البريد",
    "Message Notification": "تنبيه الرسالة",
    "Message Subtype": "النوع الفرعي للرسالة",
    "Microsoft Outlook Mixin": "خليط Microsoft Outlook",
    "Mixin for Bus Sync": "خليط مزامنة الناقل",
    "Mock version of an account move line used for simulations":
        "نسخة تجريبية من بند قيد محاسبي تُستخدم في المحاكاة",
    "OAuth 2.1 Authorization Code": "رمز تخويل OAuth 2.1",
    "OAuth Client Application": "تطبيق عميل OAuth",
    "Order Templates": "قوالب الأوامر",
    "Outgoing Mail": "البريد الصادر",
    "Payroll Configuration": "تهيئة الرواتب",
    "Payroll Warning": "تنبيه الرواتب",
    "Payslip Adjustment": "تسوية قسيمة الراتب",
    "Pending Channel Last Interest Update": "تحديث آخر اهتمام بالقناة المعلّقة",
    "Pending payment data payload to process": "بيانات الدفع المعلّقة الجاهزة للمعالجة",
    "Poll": "استطلاع",
    "Poll option": "خيار الاستطلاع",
    "Poll vote": "صوت في الاستطلاع",
    "Portal Entry": "مدخل البوابة",
    "Prepare Location Labels": "تحضير ملصقات المواقع",
    "Prepare Operation Type Labels": "تحضير ملصقات أنواع العمليات",
    "Prepare Package Labels": "تحضير ملصقات الحزم",
    "Product Catalog Line Mixin": "خليط بند كتالوج المنتجات",
    "Profiling Query": "استعلام قياس الأداء",
    "Profiling Result": "نتيجة قياس الأداء",
    "Progress of Scheduled Action": "تقدّم الإجراء المجدول",
    "Project Tag": "وسم المشروع",
    "Public Holiday Preview Wizard": "معالج معاينة العطل الرسمية",
    "Public Holiday Preview Wizard Line": "بند معالج معاينة العطل الرسمية",
    "Qweb Field": "حقل QWeb",
    "Qweb Field Datetime": "حقل QWeb للتاريخ والوقت",
    "Qweb Field Float Time": "حقل QWeb للوقت العشري",
    "Qweb field one2many": "حقل QWeb من نوع one2many",
    "Return Reason": "سبب الإرجاع",
    "Sample Digest Wizard": "معالج الملخص التجريبي",
    "Set Homework Location Wizard": "معالج تحديد موقع العمل من المنزل",
    "Skill for job position": "المهارة المطلوبة للوظيفة",
    "Stock Allocation Report": "تقرير تخصيص المخزون",
    "Stock Orderpoint Min-Max Suggestion": "اقتراح الحد الأدنى والأقصى لنقطة الطلب",
    "Stock delivery time information": "معلومات مدة التسليم من المخزون",
    "Subscription Dashboard Helper": "مساعد لوحة بيانات الاشتراكات",
    "Task time spent per stage": "الوقت المنقضي على المهمة حسب المرحلة",
    "Technical model to group PO for call to tenders":
        "نموذج تقني لتجميع أوامر الشراء في دعوة المناقصة",
    "Thread with suggested subject": "محادثة بموضوع مقترح",
    "Time Off Per Employee Summary / Report": "ملخص وتقرير الإجازات لكل موظف",
    "Time Rule": "قاعدة الوقت",
    "Time Rule Allocation Credit Log": "سجل أرصدة تخصيص قاعدة الوقت",
    "Time Rule Source Mixin": "خليط مصدر قاعدة الوقت",
    "Transient model for bank statement line": "نموذج مؤقت لبند كشف الحساب البنكي",
    "Triggered Action": "إجراء مُستدعى",
    "UTM Medium": "وسيط الحملة",
    "UTM Mixin": "خليط مصادر الحملات",
    "UTM Tag": "وسم الحملة",
    "Unit of Measure for price per unit on products.":
        "وحدة القياس لسعر الوحدة على المنتجات.",
    "User API Key": "مفتاح واجهة برمجة التطبيقات للمستخدم",
    "User Calendar": "تقويم المستخدم",
    "Wizard in case PO still has open alternative requests for quotation":
        "معالج لحالة بقاء طلبات عروض سعر بديلة مفتوحة على أمر الشراء",
    "Wizard that splits journal items into multiple journal items":
        "معالج يقسّم بند اليومية إلى عدة بنود",
    "Wizard to preset values for alternative PO":
        "معالج لتهيئة قيم أمر الشراء البديل مسبقًا",
    "Wizard to show previews of account moves related to pay runs.":
        "معالج لعرض معاينات القيود المحاسبية المرتبطة بدورات الرواتب.",
    "Wizard used to apply depreciations models on ledger assets":
        "معالج لتطبيق نماذج الإهلاك على أصول الدفتر",
    "Work Entries Employee": "موظف قيود العمل",
    "Work Entry Export Employee": "موظف تصدير قيد العمل",
    "Working File Sheet": "ورقة ملف العمل",
    "Zero Demand Confirmation": "تأكيد الطلب الصفري",
}

FIELDS = {}
FIELDS["# Collaborators"] = "عدد المتعاونين"
FIELDS["# Contracts"] = "عدد العقود"
FIELDS["# Purchase Orders"] = "عدد أوامر الشراء"
FIELDS["# Reconciled Bank Transactions"] = "عدد الحركات البنكية المسوّاة"
FIELDS["# Tasks"] = "عدد المهام"
FIELDS["# of Done Tasks"] = "عدد المهام المنجزة"
FIELDS["'Not Subject to VAT' Available"] = "خيار «غير خاضع للقيمة المضافة» متاح"
FIELDS["AI Agent Sources"] = "مصادر الوكيل الذكي"
FIELDS["AVCO Value"] = "قيمة التكلفة المتوسطة"
FIELDS["Access Count"] = "عدد مرات الوصول"
FIELDS["Access Instruction Message"] = "رسالة إرشادات الوصول"
FIELDS["Access Role"] = "دور الوصول"
FIELDS["Access Rules"] = "قواعد الوصول"
FIELDS["Accessible"] = "قابل للوصول"
FIELDS["Account Reconcile Model Line"] = "بند نموذج التسوية المحاسبية"
FIELDS["Account Return Periodicity Label"] = "تسمية دورية الإقرار المحاسبي"
FIELDS["Accrual Entries"] = "قيود الاستحقاق"
FIELDS["Accrual Move Count"] = "عدد قيود الاستحقاق"
FIELDS["Accrual Type"] = "نوع الاستحقاق"
FIELDS["Accrual Validity"] = "صلاحية الاستحقاق"
FIELDS["Accrual Validity Count"] = "مدة صلاحية الاستحقاق"
FIELDS["Accrual Validity Type"] = "نوع صلاحية الاستحقاق"
FIELDS["Accrued Gain Time"] = "الوقت المستحق المكتسب"
FIELDS["Accumulated Account"] = "حساب المجمّع"
FIELDS["Action With Unused Accruals"] = "الإجراء على الاستحقاقات غير المستخدمة"
FIELDS["Active Account"] = "الحساب النشط"
FIELDS["Active Analytic Account"] = "الحساب التحليلي النشط"
FIELDS["Active Fallback"] = "البديل النشط"
FIELDS["Active Selection"] = "الاختيار النشط"
FIELDS["Activity Type Available"] = "نوع النشاط متاح"
FIELDS["Added Value Type"] = "نوع القيمة المضافة"
FIELDS["Additional Cc contacts"] = "جهات اتصال نسخة إضافية"
FIELDS["Additional Identifiers"] = "معرّفات إضافية"
FIELDS["Address (without name)"] = "العنوان (دون الاسم)"
FIELDS["Address inline (without name)"] = "العنوان في سطر واحد (دون الاسم)"
FIELDS["Advance Account"] = "حساب الدفعة المقدمة"
FIELDS["Affected Payslip Count"] = "عدد قسائم الرواتب المتأثرة"
FIELDS["Affected Payslips"] = "قسائم الرواتب المتأثرة"
FIELDS["Affected Versions"] = "النسخ المتأثرة"
FIELDS["All Day Duration"] = "مدة اليوم الكامل"
FIELDS["Allocate to"] = "تخصيص إلى"
FIELDS["Allocation Display Warning"] = "تنبيه عرض التخصيص"
FIELDS["Allocation from working schedule"] = "التخصيص من جدول العمل"
FIELDS["Allow Invoice Overages"] = "السماح بتجاوز الفاتورة"
FIELDS["Allow Multiple Options"] = "السماح بخيارات متعددة"
FIELDS["Allow Negative"] = "السماح بالقيم السالبة"
FIELDS["Allow Recurring Tasks"] = "السماح بالمهام المتكررة"
FIELDS["Allow Spontaneous Returns"] = "السماح بالإرجاع التلقائي"
FIELDS["Allow Task Dependencies"] = "السماح بتبعيات المهام"
FIELDS["Allowed Agents"] = "الوكلاء المسموح بهم"
FIELDS["Allowed Client ID Metadata Document (CIMD)"] = \
    "مستند بيانات معرّف العميل المسموح (CIMD)"
FIELDS["Allowed Field"] = "الحقل المسموح"
FIELDS["Allowed Index Types"] = "أنواع الفهارس المسموحة"
FIELDS["Allowed Picking"] = "الإذن المسموح"
FIELDS["Allowed Reconcile Model"] = "نموذج التسوية المسموح"
FIELDS["Allowed Request Durations"] = "مدد الطلب المسموحة"
FIELDS["Allowed Users"] = "المستخدمون المسموح لهم"
FIELDS["Allowed Versions"] = "النسخ المسموحة"
FIELDS["Allowed Work Entry Type"] = "نوع قيد العمل المسموح"
FIELDS["Alternative POs"] = "أوامر الشراء البديلة"
FIELDS["Always Active"] = "نشط دائمًا"
FIELDS["Aml"] = "بند القيد"
FIELDS["Amount Remaining"] = "المبلغ المتبقي"
FIELDS["Amount Selection"] = "اختيار المبلغ"
FIELDS["Amount per Day"] = "المبلغ لكل يوم"
FIELDS["Amount per Hour"] = "المبلغ لكل ساعة"
FIELDS["Apikey Expiration Date"] = "تاريخ انتهاء مفتاح الواجهة"
FIELDS["Applies on"] = "يُطبّق على"
FIELDS["Apply Date"] = "تاريخ التطبيق"
FIELDS["Apply Friday"] = "يُطبّق الجمعة"
FIELDS["Apply Immediately"] = "تطبيق فوري"
FIELDS["Apply Monday"] = "يُطبّق الاثنين"
FIELDS["Apply On Public Holidays"] = "يُطبّق في العطل الرسمية"
FIELDS["Apply Saturday"] = "يُطبّق السبت"
FIELDS["Apply Sunday"] = "يُطبّق الأحد"
FIELDS["Apply Thursday"] = "يُطبّق الخميس"
FIELDS["Apply Tuesday"] = "يُطبّق الثلاثاء"
FIELDS["Apply Wednesday"] = "يُطبّق الأربعاء"
FIELDS["Approver Reminder Days"] = "أيام تذكير المعتمد"
FIELDS["Arch Blob"] = "بنية العرض المخزّنة"
FIELDS["Archive Employee On"] = "أرشفة الموظف في"
FIELDS["Artifacts"] = "المخرجات"
FIELDS["Ask for Ratings"] = "طلب التقييمات"
FIELDS["Asset Account Properties"] = "خصائص حساب الأصل"
FIELDS["Asset Expense Account"] = "حساب مصروف الأصل"
FIELDS["Asset Value"] = "قيمة الأصل"
FIELDS["Asset Variants"] = "متغيّرات الأصل"
FIELDS["Assignable Portal Users"] = "مستخدمو البوابة القابلون للتعيين"
FIELDS["Assigned Pricelist"] = "قائمة الأسعار المعيّنة"
FIELDS["Assigned Role"] = "الدور المعيّن"
FIELDS["Associated Timesheets"] = "الجداول الزمنية المرتبطة"
FIELDS["Attach receipts to future customer invoices"] = \
    "إرفاق الإيصالات بفواتير العملاء المستقبلية"
FIELDS["Attachment Is Visible"] = "المرفق مرئي"
FIELDS["Attachment Links Info"] = "معلومات روابط المرفقات"
FIELDS["Attachment links"] = "روابط المرفقات"
FIELDS["Auto Post"] = "النشر التلقائي"
FIELDS["Auto-Assignment Rules"] = "قواعد التعيين التلقائي"
FIELDS["Auto-confirm"] = "التأكيد التلقائي"
FIELDS["Autofill"] = "التعبئة التلقائية"
FIELDS["Automatic Batches"] = "الدفعات التلقائية"
FIELDS["Automatically confirm tool calls for the session"] = \
    "تأكيد استدعاءات الأدوات تلقائيًا في الجلسة"
FIELDS["Availability Time"] = "وقت التوفر"
FIELDS["Available Additional Identifiers Metadata"] = \
    "بيانات المعرّفات الإضافية المتاحة"
FIELDS["Available From"] = "متاح من"
FIELDS["Available Packaging"] = "التعبئة المتاحة"
FIELDS["Available Return Partner Bank"] = "بنك الشريك المتاح للإرجاع"
FIELDS["Available Scopes Count"] = "عدد النطاقات المتاحة"
FIELDS["Available in MCP"] = "متاح في MCP"
FIELDS["Available in Salary Structure"] = "متاح في هيكل الراتب"
FIELDS["Available on Payslip"] = "متاح في قسيمة الراتب"
FIELDS["BIC/SWIFT"] = "رمز BIC/SWIFT"
FIELDS["Balance Amount"] = "مبلغ الرصيد"
FIELDS["Base Url"] = "الرابط الأساسي"
FIELDS["Batch Creation"] = "إنشاء الدفعة"
FIELDS["Batch Payroll Journal Items"] = "بنود يومية الرواتب المجمّعة"
FIELDS["Batch Payroll Move Lines"] = "بنود قيد الرواتب المجمّعة"
FIELDS["Batch Properties"] = "خصائص الدفعة"
FIELDS["Batch Transfer Name"] = "اسم التحويل المجمّع"
FIELDS["Batch UUID"] = "المعرّف الفريد للدفعة"
FIELDS["Batch, Wave & Cluster Transfers"] = "التحويلات المجمّعة والموجية والعنقودية"
FIELDS["Batches"] = "الدفعات"
FIELDS["Beneficiary"] = "المستفيد"
FIELDS["Benefit Field"] = "حقل الميزة"
FIELDS["Benefit Source"] = "مصدر الميزة"
FIELDS["Benefit Type"] = "نوع الميزة"
FIELDS["Bill Matched Ratio"] = "نسبة مطابقة الفاتورة"
FIELDS["Bill Paid By Employee"] = "فاتورة دفعها الموظف"
FIELDS["Bill to Receive"] = "فاتورة منتظرة"
FIELDS["Billable Target"] = "المستهدف القابل للفوترة"
FIELDS["Billable Time Leaderboard"] = "ترتيب الوقت القابل للفوترة"
FIELDS["Billable Time Targets"] = "مستهدفات الوقت القابل للفوترة"
FIELDS["Billed Not Received Account"] = "حساب المفوتر غير المستلم"
FIELDS["Billed Not Received Account Active"] = "حساب المفوتر غير المستلم نشط"
FIELDS["Billing Target"] = "مستهدف الفوترة"
FIELDS["Bills to Receive Account"] = "حساب الفواتير المنتظرة"
FIELDS["Bills to Receive Account Active"] = "حساب الفواتير المنتظرة نشط"
FIELDS["Binary"] = "ثنائي"
FIELDS["Birthday Month"] = "شهر الميلاد"
FIELDS["Block Mail"] = "حجب البريد"
FIELDS["Block Payslips"] = "حجب قسائم الرواتب"
FIELDS["Bookmarked"] = "محفوظ في المفضلة"
FIELDS["Bookmarked By"] = "حفظه في المفضلة"
FIELDS["Boolean Value"] = "قيمة منطقية"
FIELDS["Browser Language"] = "لغة المتصفح"
FIELDS["Browser Version"] = "إصدار المتصفح"
FIELDS["Button Name"] = "اسم الزر"
FIELDS["COGS lines"] = "بنود تكلفة المبيعات"
FIELDS["COGS stock moves"] = "حركات مخزون تكلفة المبيعات"
FIELDS["Cached Followup Report"] = "تقرير المتابعة المخزّن"
FIELDS["Calculation Explanation"] = "شرح الحساب"
FIELDS["Calendar Display Name"] = "اسم التقويم المعروض"
FIELDS["Calendar Source"] = "مصدر التقويم"
FIELDS["Calendar Type"] = "نوع التقويم"
FIELDS["Calendar User"] = "مستخدم التقويم"
FIELDS["Callback Model"] = "نموذج الاستدعاء"
FIELDS["Can Back To Approve"] = "يمكن إرجاعه للاعتماد"
FIELDS["Can Be Carryover"] = "قابل للترحيل"
FIELDS["Can Be In Contract"] = "يمكن إدراجه في العقد"
FIELDS["Can Be Marked As Done"] = "يمكن تعليمه كمنجز"
FIELDS["Can Cancel"] = "يمكن الإلغاء"
FIELDS["Can Configure Later"] = "يمكن تهيئته لاحقًا"
FIELDS["Can Edit Account"] = "يمكن تعديل الحساب"
FIELDS["Can Edit Asset Accounts"] = "يمكن تعديل حسابات الأصول"
FIELDS["Can Join"] = "يمكن الانضمام"
FIELDS["Can Leave"] = "يمكن المغادرة"
FIELDS["Can Mark Milestone As Done"] = "يمكن تعليم المرحلة كمنجزة"
FIELDS["Can Modify Value Type"] = "يمكن تعديل نوع القيمة"
FIELDS["Can Reschedule"] = "يمكن إعادة الجدولة"
FIELDS["Can Self Edit Readonly Channel"] = "يمكنه تعديل قناة للقراءة فقط"
FIELDS["Can User access"] = "يمكن للمستخدم الوصول"
FIELDS["Can be requested"] = "قابل للطلب"
FIELDS["Can be used for outgoing payments"] = "يمكن استخدامه للمدفوعات الصادرة"
FIELDS["Cap Accrued Time"] = "سقف الوقت المستحق"
FIELDS["Cap Accrued Time Yearly"] = "سقف الوقت المستحق سنويًا"
FIELDS["Capped Wage Amount"] = "مبلغ الأجر بعد السقف"
FIELDS["Carried over days expiration date"] = "تاريخ انتهاء الأيام المرحّلة"
FIELDS["Carry-Over Time"] = "الوقت المرحّل"
FIELDS["Carryover Day"] = "يوم الترحيل"
FIELDS["Carryover Month"] = "شهر الترحيل"
FIELDS["Carryover Options"] = "خيارات الترحيل"
FIELDS["Cars Count"] = "عدد السيارات"
FIELDS["Cash Rounding Loss Account"] = "حساب خسارة تقريب النقد"
FIELDS["Cash Rounding Profit Account"] = "حساب ربح تقريب النقد"
FIELDS["Catalog Is In Order"] = "البند مدرج في الأمر"
FIELDS["Catalog Is In Selected Section"] = "البند في القسم المحدد"
FIELDS["Catalog Value (Tax Incl.)"] = "قيمة الكتالوج (شاملة الضريبة)"
FIELDS["Catalog Value (VAT Incl.)"] = "قيمة الكتالوج (شاملة القيمة المضافة)"
FIELDS["Catchall"] = "البريد الجامع"
FIELDS["Category Report"] = "تقرير الفئة"
FIELDS["Cc (Partners)"] = "نسخة (الشركاء)"
FIELDS["Cc Usage Allowed"] = "السماح باستخدام النسخة"
FIELDS["Certification Skill Type Count"] = "عدد أنواع مهارات الشهادات"
FIELDS["Chains To Hash With Gaps"] = "السلاسل المطلوب بصمها مع الفراغات"
FIELDS["Channel Role"] = "دور القناة"
FIELDS["Checked"] = "مُدقّق"
FIELDS["Checksum"] = "البصمة"
FIELDS["Checksum/SHA1"] = "البصمة/SHA1"
FIELDS["Child All Count"] = "عدد الأبناء الكلي"
FIELDS["Child Transaction Count"] = "عدد الحركات الفرعية"
FIELDS["Client Name"] = "اسم العميل"
FIELDS["Closed Sub-tasks Count"] = "عدد المهام الفرعية المغلقة"
FIELDS["Closed Task Count"] = "عدد المهام المغلقة"
FIELDS["Closed Task Percentage"] = "نسبة المهام المغلقة"
FIELDS["Closing On"] = "الإغلاق في"
FIELDS["Code Challenge"] = "تحدي الرمز"
FIELDS["Cogs Origin"] = "مصدر تكلفة المبيعات"
FIELDS["Color Class"] = "صنف اللون"
FIELDS["Company Advance Tax Payment Account"] = "حساب دفعة الضريبة المقدمة للشركة"
FIELDS["Company Subtotal"] = "المجموع الجزئي للشركة"
FIELDS["Company Tax Payable Account"] = "حساب الضريبة المستحقة على الشركة"
FIELDS["Company Tax Receivable Account"] = "حساب الضريبة المستحقة للشركة"
FIELDS["Company Timezone"] = "المنطقة الزمنية للشركة"
FIELDS["Complete Address inline"] = "العنوان الكامل في سطر واحد"
FIELDS["Completed Task Percentage"] = "نسبة المهام المكتملة"
FIELDS["Config Card"] = "بطاقة التهيئة"
FIELDS["Copy Products"] = "نسخ المنتجات"
FIELDS["Correction Net Delta"] = "صافي فرق التصحيح"
FIELDS["Cost Field"] = "حقل التكلفة"
FIELDS["Cost Field (Public)"] = "حقل التكلفة (عام)"
FIELDS["Cost Field Name"] = "اسم حقل التكلفة"
FIELDS["Cost by Unit"] = "التكلفة لكل وحدة"
FIELDS["Count As"] = "يُحسب كـ"
FIELDS["Count Days as"] = "حساب الأيام كـ"
FIELDS["Count Picking Batch"] = "عدد دفعات الأذون"
FIELDS["Country Work Entry Type"] = "نوع قيد العمل حسب البلد"
FIELDS["Created By User"] = "أنشأه المستخدم"
FIELDS["Cron"] = "المجدول"
FIELDS["Current Date Employee Record"] = "سجل الموظف بتاريخ اليوم"
FIELDS["Current Employee Record"] = "سجل الموظف الحالي"
FIELDS["Current Membership Record"] = "سجل العضوية الحالي"
FIELDS["Current Payroll Configuration"] = "تهيئة الرواتب الحالية"
FIELDS["Current Selected Variant"] = "المتغيّر المحدد حاليًا"
FIELDS["Current Time Type"] = "نوع الوقت الحالي"
FIELDS["Custom Quantity"] = "كمية مخصصة"
FIELDS["Customer Order"] = "أمر العميل"
FIELDS["Customer Product Reference"] = "مرجع المنتج عند العميل"
FIELDS["Daily Demand"] = "الطلب اليومي"
FIELDS["Danger Level"] = "مستوى الخطورة"
FIELDS["Date Precision"] = "دقة التاريخ"
FIELDS["Date To Review"] = "تاريخ المراجعة"
FIELDS["Date of Salary Increase"] = "تاريخ زيادة الراتب"
FIELDS["Date of the closest next accrual event (accrual, carryover date, expiring carriedover days, ...)"] = \
    "تاريخ أقرب حدث استحقاق قادم (استحقاق، تاريخ ترحيل، انتهاء أيام مرحّلة، ...)"
FIELDS["Date of the last accrual allocation"] = "تاريخ آخر تخصيص استحقاق"
FIELDS["Date of the last executed accrual event (accrual, carryover date, expiring carriedover days, ...)"] = \
    "تاريخ آخر حدث استحقاق نُفّذ (استحقاق، تاريخ ترحيل، انتهاء أيام مرحّلة، ...)"
FIELDS["Day Week String"] = "اليوم من الأسبوع"
FIELDS["Days per Week"] = "الأيام في الأسبوع"
FIELDS["Default Stock Location"] = "موقع المخزون الافتراضي"
FIELDS["Deferred"] = "مؤجل"
FIELDS["Deferred Account"] = "الحساب المؤجل"
FIELDS["Deferred Expense Account Active"] = "حساب المصروف المؤجل نشط"
FIELDS["Deferred Expense Periodicity"] = "دورية المصروف المؤجل"
FIELDS["Deferred Revenue Account Active"] = "حساب الإيراد المؤجل نشط"
FIELDS["Deferred Revenue Periodicity"] = "دورية الإيراد المؤجل"
FIELDS["Deferred Time Off Manager"] = "مدير الإجازات المرحّلة"
FIELDS["Delivered (%)"] = "المسلّم (%)"
FIELDS["Demand in Product UoM"] = "الطلب بوحدة قياس المنتج"
FIELDS["Demand is"] = "الطلب هو"
FIELDS["Department Color"] = "لون القسم"
FIELDS["Dependency Warning"] = "تنبيه التبعية"
FIELDS["Depreciated at import"] = "مُهلك عند الاستيراد"
FIELDS["Depreciation Model"] = "نموذج الإهلاك"
FIELDS["Depreciation Rate"] = "معدل الإهلاك"
FIELDS["Derived Assets"] = "الأصول المشتقة"
FIELDS["Description of Card"] = "وصف البطاقة"
FIELDS["Digests"] = "الملخصات الدورية"
FIELDS["Digitization mode on loans"] = "وضع الرقمنة في القروض"
FIELDS["Direct Subordinates Count"] = "عدد المرؤوسين المباشرين"
FIELDS["Disable chart to speed up dashboard"] = \
    "تعطيل الرسم البياني لتسريع لوحة البيانات"
FIELDS["Discuss Call History"] = "سجل مكالمات المحادثات"
FIELDS["Dismissal Date"] = "تاريخ إنهاء الخدمة"
FIELDS["Display Asset Accounts"] = "عرض حسابات الأصول"
FIELDS["Display Auto Complete Field"] = "عرض حقل الإكمال التلقائي"
FIELDS["Display Batch Button"] = "عرض زر الدفعة"
FIELDS["Display Calendar"] = "عرض التقويم"
FIELDS["Display Depreciation Model"] = "عرض نموذج الإهلاك"
FIELDS["Display Follow Button"] = "عرض زر المتابعة"
FIELDS["Display Hours"] = "عرض الساعات"
FIELDS["Display In Project"] = "العرض في المشروع"
FIELDS["Display Matching Tag"] = "عرض وسم المطابقة"
FIELDS["Display Parent Task Button"] = "عرض زر المهمة الأم"
FIELDS["Display Product Images"] = "عرض صور المنتجات"
FIELDS["Display Sales Stat Buttons"] = "عرض أزرار إحصاءات المبيعات"
FIELDS["Display Timesheet Stats"] = "عرض إحصاءات الجداول الزمنية"
FIELDS["Display Warning Dependency In Gantt"] = "عرض تنبيه التبعية في مخطط جانت"
FIELDS["Display project"] = "عرض المشروع"
FIELDS["Division Code"] = "رمز القسم"
FIELDS["Division Name"] = "اسم القسم"
FIELDS["Does this payment recover previous recoverable amounts"] = \
    "هل تستردّ هذه الدفعة مبالغ قابلة للاسترداد سابقة"
FIELDS["Down payment Account Active"] = "حساب الدفعة المقدمة نشط"
FIELDS["Driving License Name"] = "اسم رخصة القيادة"
FIELDS["Dtstart"] = "تاريخ البداية"
FIELDS["Due In"] = "يستحق في"
FIELDS["Duplicate Entry"] = "قيد مكرر"
FIELDS["Duplicated Lead"] = "عميل محتمل مكرر"
FIELDS["Duplicated Lead Ids Domain"] = "نطاق معرّفات العملاء المحتملين المكررين"
FIELDS["Duration Based"] = "قائم على المدة"
FIELDS["Dynamic Client Registration"] = "تسجيل العميل الديناميكي"
FIELDS["Edi Customer Product Ref"] = "مرجع منتج العميل في التبادل الإلكتروني"
FIELDS["Email Alert"] = "تنبيه بالبريد"
FIELDS["Email Message"] = "رسالة البريد"
FIELDS["Email Notification Allow Header"] = "ترويسة السماح بتنبيهات البريد"
FIELDS["Email To"] = "البريد إلى"
FIELDS["Embedding Status"] = "حالة التضمين"
FIELDS["Embedding error"] = "خطأ في التضمين"
FIELDS["Emergency Phone Formatted"] = "هاتف الطوارئ المنسّق"
FIELDS["Emergency Phone Sanitized"] = "هاتف الطوارئ المصحّح"
FIELDS["Employee Frequency"] = "تكرار الموظف"
FIELDS["Employee Record Related Field"] = "الحقل المرتبط بسجل الموظف"
FIELDS["Employee Records Count"] = "عدد سجلات الموظفين"
FIELDS["Employee Reminder Days"] = "أيام تذكير الموظف"
FIELDS["Employee Tolerance"] = "هامش تسامح الموظف"
FIELDS["Employee Types"] = "أنواع الموظفين"
FIELDS["Employee Version Ids Count"] = "عدد نسخ سجل الموظف"
FIELDS["Employee Version Issues"] = "ملاحظات على نسخة سجل الموظف"
FIELDS["Employees on Time Off"] = "الموظفون في إجازة"
FIELDS["Employer Tolerance"] = "هامش تسامح صاحب العمل"
FIELDS["Enable resource restriction for the session"] = \
    "تمكين تقييد الموارد في الجلسة"
FIELDS["Enable think longer option for the session"] = \
    "تمكين خيار التفكير الأطول في الجلسة"
FIELDS["Enable web search capability for the session"] = \
    "تمكين البحث على الويب في الجلسة"
FIELDS["Encode Uom In Days"] = "إدخال وحدة القياس بالأيام"
FIELDS["Encoding Uom"] = "وحدة قياس الإدخال"
FIELDS["End (ms)"] = "النهاية (مللي ثانية)"
FIELDS["End Reason"] = "سبب الإنهاء"
FIELDS["End of Service"] = "نهاية الخدمة"
FIELDS["Ended Poll"] = "استطلاع منتهٍ"
FIELDS["Epd Dirty"] = "خصم السداد المبكر يحتاج إعادة حساب"
FIELDS["Epd Key"] = "مفتاح خصم السداد المبكر"
FIELDS["Epd Needed"] = "خصم السداد المبكر مطلوب"
FIELDS["Error Description"] = "وصف الخطأ"
FIELDS["Error Traceback"] = "تتبّع الخطأ"
FIELDS["Estimated Cost Ratio"] = "نسبة التكلفة التقديرية"
FIELDS["Even if assigned"] = "حتى إذا كان معيّنًا"
FIELDS["Existing Bill"] = "فاتورة قائمة"
FIELDS["Existing Employee"] = "موظف قائم"
FIELDS["Existing Expense"] = "نفقة قائمة"
FIELDS["Expected Cost"] = "التكلفة المتوقعة"
FIELDS["Explanation"] = "الشرح"
FIELDS["Explanation Template"] = "قالب الشرح"
FIELDS["Extra Amount"] = "مبلغ إضافي"
FIELDS["Extra Packagings"] = "تعبئة إضافية"
FIELDS["Extra Total Fields"] = "حقول إجماليات إضافية"
FIELDS["Extra lines of Code"] = "أسطر برمجية إضافية"
FIELDS["FROM Filtering"] = "تصفية المُرسِل"
FIELDS["FTE"] = "المكافئ بدوام كامل"
FIELDS["Filter Enabled"] = "المرشح مُمكّن"
FIELDS["First Day"] = "اليوم الأول"
FIELDS["First Month"] = "الشهر الأول"
FIELDS["First Month Day"] = "يوم الشهر الأول"
FIELDS["First Payrun Month"] = "شهر أول دورة رواتب"
FIELDS["Fiscal Country Code of the Company"] = "رمز الدولة الضريبية للشركة"
FIELDS["Fiscal Year Search"] = "البحث في السنة المالية"
FIELDS["Fixed Term"] = "مدة محددة"
FIELDS["Followed Project"] = "المشروع المتابع"
FIELDS["Followup Single Currency"] = "متابعة بعملة واحدة"
FIELDS["Force Footer"] = "إلزام التذييل"
FIELDS["Force Header"] = "إلزام الترويسة"
FIELDS["Force PDF Engine"] = "إلزام محرّك PDF"
FIELDS["Forecasted Location"] = "الموقع المتوقع"
FIELDS["Formatted Number"] = "الرقم المنسّق"
FIELDS["Formatted Query"] = "الاستعلام المنسّق"
FIELDS["Free To Use"] = "متاح للاستخدام"
FIELDS["Fridays"] = "أيام الجمعة"
FIELDS["Full Query"] = "الاستعلام الكامل"
FIELDS["GIF id from Tenor"] = "معرّف GIF من Tenor"
FIELDS["GLN"] = "رقم الموقع العالمي GLN"
FIELDS["Generate new file each time the report is printed"] = \
    "توليد ملف جديد في كل مرة يُطبع التقرير"
FIELDS["Generated From"] = "مُولَّد من"
FIELDS["Generated Project"] = "المشروع المُولَّد"
FIELDS["Generated Task"] = "المهمة المُولَّدة"
FIELDS["Generation Mode"] = "وضع التوليد"
FIELDS["Global Filters"] = "المرشحات العامة"
FIELDS["Google Calendar URL"] = "رابط تقويم Google"
FIELDS["Google Map Iframe"] = "إطار خريطة Google"
FIELDS["Group Responsibles"] = "مسؤولو المجموعة"
FIELDS["Group batch lines"] = "تجميع بنود الدفعة"
FIELDS["Group by Date"] = "التجميع حسب التاريخ"
FIELDS["Group by Destination Location"] = "التجميع حسب موقع الوصول"
FIELDS["Group by Source Location"] = "التجميع حسب موقع المصدر"
FIELDS["Has Active Employee"] = "له موظف نشط"
FIELDS["Has Activity Plans"] = "له خطط أنشطة"
FIELDS["Has Admin Access"] = "له صلاحية إدارية"
FIELDS["Has Audio"] = "يحتوي صوتًا"
FIELDS["Has Available So"] = "له أمر بيع متاح"
FIELDS["Has Diff"] = "به فرق"
FIELDS["Has Displayed Warning Upsell"] = "عُرض تنبيه البيع الإضافي"
FIELDS["Has Existing Bill"] = "له فاتورة قائمة"
FIELDS["Has Expense Job Position Limit"] = "له حد نفقات حسب الوظيفة"
FIELDS["Has Late And Unreached Milestone"] = "له مرحلة متأخرة لم تُدرك"
FIELDS["Has Locking Assets"] = "له أصول مُقيّدة"
FIELDS["Has Media Output"] = "له مخرجات وسائط"
FIELDS["Has Overages"] = "به تجاوزات"
FIELDS["Has Poll"] = "به استطلاع"
FIELDS["Has Productless Lines"] = "به بنود بلا منتج"
FIELDS["Has Project Template"] = "له قالب مشروع"
FIELDS["Has Read Access"] = "له صلاحية القراءة"
FIELDS["Has Recording"] = "له تسجيل"
FIELDS["Has Recurrent Events"] = "له أحداث متكررة"
FIELDS["Has SO to Invoice"] = "له أمر بيع بانتظار الفوترة"
FIELDS["Has Tax ID"] = "له رقم ضريبي"
FIELDS["Has Transcript"] = "له نص مكتوب"
FIELDS["Has Video"] = "يحتوي فيديو"
FIELDS["Has Wrong Company Data"] = "به بيانات شركة خاطئة"
FIELDS["Has Wrong Leaves"] = "به إجازات خاطئة"
FIELDS["Has a SO with an invoice status of No"] = "له أمر بيع حالته الفوترة «لا»"
FIELDS["Has unread messages"] = "به رسائل غير مقروءة"
FIELDS["Hatched"] = "مظلّل"
FIELDS["Hide Accrual Plan"] = "إخفاء خطة الاستحقاق"
FIELDS["Hide Amount"] = "إخفاء المبلغ"
FIELDS["Hide Payment Method"] = "إخفاء طريقة الدفع"
FIELDS["Hide Prompt Button Page"] = "إخفاء صفحة زر الموجّه"
FIELDS["Hide Resource Calendar"] = "إخفاء تقويم الموارد"
FIELDS["Hours Per Day"] = "الساعات في اليوم"
FIELDS["Hours Per Week"] = "الساعات في الأسبوع"
FIELDS["Hours per Day"] = "الساعات في اليوم"
FIELDS["Hr Expense"] = "نفقة الموظف"
FIELDS["Html Value"] = "قيمة HTML"
FIELDS["IBAN"] = "رقم الحساب المصرفي الدولي IBAN"
FIELDS["ISO Code"] = "رمز ISO"
FIELDS["ISO code"] = "رمز ISO"
FIELDS["Iap Service Pack Identifier"] = "معرّف حزمة خدمات الشراء داخل التطبيق"
FIELDS["Id Card Name"] = "اسم البطاقة المدنية"
FIELDS["Impacted Application Count"] = "عدد التطبيقات المتأثرة"
FIELDS["Impacted Module Count"] = "عدد الوحدات المتأثرة"
FIELDS["Impacted applications"] = "التطبيقات المتأثرة"
FIELDS["Implied By Count"] = "عدد ما يستلزمه"
FIELDS["Implied Count"] = "عدد المستلزمات"
FIELDS["Import Account Depreciation"] = "استيراد إهلاك الحساب"
FIELDS["Import Account Depreciation Expense"] = "استيراد حساب مصروف الإهلاك"
FIELDS["Import Summary Have Data"] = "ملخص الاستيراد يحتوي بيانات"
FIELDS["Import Summary Len Account"] = "عدد الحسابات في ملخص الاستيراد"
FIELDS["Import Summary Len Journal"] = "عدد اليوميات في ملخص الاستيراد"
FIELDS["Import Summary Len Move"] = "عدد القيود في ملخص الاستيراد"
FIELDS["Import Summary Len Partner"] = "عدد الشركاء في ملخص الاستيراد"
FIELDS["Import Summary Len Tax"] = "عدد الضرائب في ملخص الاستيراد"
FIELDS["Include Unpaid"] = "تضمين غير المدفوع"
FIELDS["Increase Rate"] = "نسبة الزيادة"
FIELDS["Indirect Subordinates Count"] = "عدد المرؤوسين غير المباشرين"
FIELDS["Initial stack trace"] = "تتبّع الخطأ الأصلي"
FIELDS["Input Name"] = "اسم المدخل"
FIELDS["Installed Provider"] = "المزوّد المثبّت"
FIELDS["Installments Mode"] = "وضع الأقساط"
FIELDS["Internet Invoice Name"] = "اسم الفاتورة الإلكترونية"
FIELDS["Inventory Closing"] = "إغلاق المخزون"
FIELDS["Inventory Cost Method"] = "طريقة تكلفة المخزون"
FIELDS["Inventory Period"] = "فترة المخزون"
FIELDS["Invitation Sent On"] = "أُرسلت الدعوة في"
FIELDS["Invoice Overages"] = "تجاوزات الفاتورة"
FIELDS["Invoice to be Issued"] = "فاتورة بانتظار الإصدار"
FIELDS["Invoiced Not Delivered Account"] = "حساب المفوتر غير المسلّم"
FIELDS["Invoiced Not Delivered Account Active"] = "حساب المفوتر غير المسلّم نشط"
FIELDS["Invoices to be Issued Account"] = "حساب الفواتير بانتظار الإصدار"
FIELDS["Invoices to be Issued Account Active"] = "حساب الفواتير بانتظار الإصدار نشط"
FIELDS["Invoicing Timesheet Enabled"] = "فوترة الجداول الزمنية مُمكّنة"
FIELDS["Ip"] = "عنوان IP"
FIELDS["Is Asking For Autopost"] = "يطلب النشر التلقائي"
FIELDS["Is Assigned"] = "معيّن"
FIELDS["Is Balance Below Warning Threshold"] = "الرصيد دون حد التنبيه"
FIELDS["Is Based On Worked Time"] = "قائم على وقت العمل الفعلي"
FIELDS["Is Billable"] = "قابل للفوترة"
FIELDS["Is Billable Select"] = "اختيار القابلية للفوترة"
FIELDS["Is Company Executive"] = "من الإدارة التنفيذية"
FIELDS["Is Correction Payslip"] = "قسيمة راتب تصحيحية"
FIELDS["Is Cost Manually Changed"] = "التكلفة عُدّلت يدويًا"
FIELDS["Is Country Fiscal Active"] = "الدولة الضريبية نشطة"
FIELDS["Is Customer Action Visible"] = "إجراء العميل مرئي"
FIELDS["Is Deadline Exceeded"] = "تجاوز الموعد النهائي"
FIELDS["Is Deadline Future"] = "الموعد النهائي مستقبلي"
FIELDS["Is Email Message Empty"] = "رسالة البريد فارغة"
FIELDS["Is Encode Uom Days"] = "الإدخال بوحدة الأيام"
FIELDS["Is Expense Exceeding Job Position Limit"] = "النفقة تتجاوز حد الوظيفة"
FIELDS["Is Extra Hours"] = "ساعات إضافية"
FIELDS["Is From Data"] = "من ملف بيانات"
FIELDS["Is Hatched"] = "مظلّل"
FIELDS["Is Internal Project"] = "مشروع داخلي"
FIELDS["Is Ledger Journal"] = "يومية دفتر الأصول"
FIELDS["Is Ledger Variant"] = "متغيّر دفتر الأصول"
FIELDS["Is Linked To Expense With Attachment"] = "مرتبط بنفقة لها مرفق"
FIELDS["Is Main Variant"] = "المتغيّر الرئيسي"
FIELDS["Is Mercado Pago Supported Country"] = "دولة مدعومة في Mercado Pago"
FIELDS["Is Milestone Deadline Exceeded"] = "تجاوز الموعد النهائي للمرحلة"
FIELDS["Is Milestone Exceeded"] = "تجاوزت المرحلة موعدها"
FIELDS["Is My Department Rule"] = "قاعدة قسمي"
FIELDS["Is Native Skill"] = "مهارة أصلية"
FIELDS["Is Own Expense"] = "نفقة شخصية"
FIELDS["Is Period Matching Periodicity"] = "الفترة مطابقة للدورية"
FIELDS["Is Pricelist Manually Set"] = "قائمة الأسعار محددة يدويًا"
FIELDS["Is Product Mandatory"] = "المنتج إلزامي"
FIELDS["Is Product Milestone"] = "منتج مرتبط بمرحلة"
FIELDS["Is STT Artifact"] = "مخرج تحويل الكلام إلى نص"
FIELDS["Is Scrap"] = "تالف"
FIELDS["Is Scrapped"] = "أُتلف"
FIELDS["Is Seized"] = "محتجز"
FIELDS["Is Self Vote"] = "تصويت على نفسه"
FIELDS["Is Standard"] = "قياسي"
FIELDS["Is Statement Posted"] = "كشف الحساب منشور"
FIELDS["Is Storno"] = "قيد عكسي"
FIELDS["Is Subordinate"] = "مرؤوس"
FIELDS["Is Time off Task"] = "مهمة إجازة"
FIELDS["Is Timer Running"] = "المؤقّت يعمل"
FIELDS["Is User Employee"] = "المستخدم موظف"
FIELDS["Is Wrong Company Version"] = "نسخة شركة خاطئة"
FIELDS["Is a Service"] = "خدمة"
FIELDS["Is an EC Sales List Return Type"] = "نوع إقرار قائمة مبيعات EC"
FIELDS["Is currency_id different from the company_currency_id"] = \
    "هل تختلف عملة السجل عن عملة الشركة"
FIELDS["Is draft"] = "مسودة"
FIELDS["Is top bar visible"] = "الشريط العلوي مرئي"
FIELDS["Is triggered from button"] = "مُستدعى من زر"
FIELDS["Job Position Limit"] = "حد الوظيفة"
FIELDS["Job Position Limit in Currency"] = "حد الوظيفة بالعملة"
FIELDS["Job Position Limits"] = "حدود الوظائف"
FIELDS["KPI Provider Visibility"] = "ظهور مزوّد مؤشرات الأداء"
FIELDS["KW Annual Leave Time-off Type"] = "نوع إجازة الكويت السنوية"
FIELDS["KW Leave Eligibility"] = "أحقية الإجازة في الكويت"
FIELDS["Kind"] = "النوع"
FIELDS["Kpi Project Task Opened Value"] = "قيمة مؤشر المهام المفتوحة"
FIELDS["Kpi Stock Delivery Count Value"] = "قيمة مؤشر عدد التسليمات"
FIELDS["Kpi Stock Receipt Count Value"] = "قيمة مؤشر عدد الاستلامات"
FIELDS["Label sanitize"] = "تصحيح التسمية"
FIELDS["Last Automatic Reminder"] = "آخر تذكير تلقائي"
FIELDS["Last Contract Date End"] = "تاريخ انتهاء آخر عقد"
FIELDS["Last Interest Dt"] = "تاريخ آخر اهتمام"
FIELDS["Last Rate Update"] = "آخر تحديث لسعر الصرف"
FIELDS["Last Reminder"] = "آخر تذكير"
FIELDS["Last Update Color"] = "لون آخر تحديث"
FIELDS["Last Update Status"] = "حالة آخر تحديث"
FIELDS["Lead Horizon Date"] = "تاريخ أفق العميل المحتمل"
FIELDS["Leave Warning"] = "تنبيه الإجازة"
FIELDS["Ledger Depreciation Model"] = "نموذج إهلاك الدفتر"
FIELDS["Ledger Group"] = "مجموعة الدفتر"
FIELDS["Line Currency"] = "عملة البند"
FIELDS["Line Number Offset"] = "إزاحة رقم البند"
FIELDS["Line Numbers"] = "أرقام البنود"
FIELDS["Link Preview Name"] = "اسم معاينة الرابط"
FIELDS["Link to matching customers"] = "الربط بالعملاء المطابقين"
FIELDS["Linked View"] = "العرض المرتبط"
FIELDS["Linked View Count"] = "عدد العروض المرتبطة"
FIELDS["List order of embedded action ids"] = "ترتيب الإجراءات المدمجة"
FIELDS["List visibility of embedded actions ids"] = "ظهور الإجراءات المدمجة"
FIELDS["Location for allocation"] = "موقع التخصيص"
FIELDS["Location name"] = "اسم الموقع"
FIELDS["Loop State"] = "حالة الحلقة"
FIELDS["MIME type"] = "نوع MIME"
FIELDS["Mail Message Id Int"] = "معرّف رسالة البريد الرقمي"
FIELDS["Main Asset"] = "الأصل الرئيسي"
FIELDS["Main Asset Model Name"] = "اسم نموذج الأصل الرئيسي"
FIELDS["Main Variant Parent"] = "أصل المتغيّر الرئيسي"
FIELDS["Maintenance Request Properties"] = "خصائص طلب الصيانة"
FIELDS["Mandatory Product"] = "منتج إلزامي"
FIELDS["Manually Modified"] = "عُدّل يدويًا"
FIELDS["Match Count"] = "عدد المطابقات"
FIELDS["Matched Invoices Count"] = "عدد الفواتير المطابقة"
FIELDS["Matching Order"] = "ترتيب المطابقة"
FIELDS["Material Resources Count"] = "عدد الموارد المادية"
FIELDS["Material Symbols Icon when completed"] = \
    "أيقونة Material Symbols عند الإنجاز"
FIELDS["Max Carriedover Duration"] = "أقصى مدة للترحيل"
FIELDS["Maximum Leads To Assign"] = "أقصى عدد عملاء محتملين للتعيين"
FIELDS["Maximum Leave"] = "أقصى إجازة"
FIELDS["Maximum Leave Yearly"] = "أقصى إجازة سنويًا"
FIELDS["Maximum lines"] = "أقصى عدد بنود"
FIELDS["Maximum transfers"] = "أقصى عدد تحويلات"
FIELDS["Media Attachment"] = "مرفق وسائط"
FIELDS["Meeting Activities"] = "أنشطة الاجتماع"
FIELDS["Meeting End"] = "نهاية الاجتماع"
FIELDS["Meeting Start"] = "بداية الاجتماع"
FIELDS["Member Indices"] = "فهارس الأعضاء"
FIELDS["Member of Department"] = "عضو في القسم"
FIELDS["Message Body Suffix"] = "لاحقة نص الرسالة"
FIELDS["Method Mode"] = "وضع الطريقة"
FIELDS["Milestone Count"] = "عدد المراحل"
FIELDS["Milestone Count Reached"] = "عدد المراحل المُدركة"
FIELDS["Milestone Date"] = "تاريخ المرحلة"
FIELDS["Milestones Reached"] = "المراحل المُدركة"
FIELDS["Min Coverage"] = "أدنى تغطية"
FIELDS["Min Max Based On Factor"] = "الحد الأدنى والأقصى حسب المعامل"
FIELDS["Mobile Phone Formatted"] = "الهاتف المحمول المنسّق"
FIELDS["Mobile Phone Sanitized"] = "الهاتف المحمول المصحّح"
FIELDS["Models to be deleted"] = "النماذج المطلوب حذفها"
FIELDS["Modified By User"] = "عدّله المستخدم"
FIELDS["Mondays"] = "أيام الاثنين"
FIELDS["Monthly Billable Target"] = "المستهدف الشهري القابل للفوترة"
FIELDS["Name Cropped"] = "الاسم مقتطع"
FIELDS["Needed Terms Dirty"] = "الشروط المطلوبة تحتاج إعادة حساب"
FIELDS["Negative Net To Report"] = "الصافي السالب للإقرار"
FIELDS["Negative amount display"] = "عرض المبالغ السالبة"
FIELDS["New Fixed Asset Account"] = "حساب الأصل الثابت الجديد"
FIELDS["New Unit Cost"] = "تكلفة الوحدة الجديدة"
FIELDS["Next Milestone"] = "المرحلة التالية"
FIELDS["Next Milestone Status"] = "حالة المرحلة التالية"
FIELDS["Next Reminder"] = "التذكير التالي"
FIELDS["Next scheduled date for approver reminder"] = \
    "التاريخ المجدول القادم لتذكير المعتمد"
FIELDS["Next scheduled date for employee reminder"] = \
    "التاريخ المجدول القادم لتذكير الموظف"
FIELDS["No Reminder"] = "بلا تذكير"
FIELDS["No Worked Days"] = "بلا أيام عمل"
FIELDS["No group label"] = "بلا تسمية مجموعة"
FIELDS["Not Depreciable"] = "غير قابل للإهلاك"
FIELDS["Not Invoiced Quantity"] = "الكمية غير المفوترة"
FIELDS["Not Subject to VAT"] = "غير خاضع للقيمة المضافة"
FIELDS["Not Subject to VAT Available"] = "خيار غير خاضع للقيمة المضافة متاح"
FIELDS["Notifications collected during a turn, that will be shown after the final response"] = \
    "التنبيهات المجمّعة خلال الدور، تُعرض بعد الردّ النهائي"
FIELDS["Number Of Days"] = "عدد الأيام"
FIELDS["Number Of Hours"] = "عدد الساعات"
FIELDS["Number Of Votes"] = "عدد الأصوات"
FIELDS["Number of Projects"] = "عدد المشاريع"
FIELDS["Number of Requests with Changes Requested"] = "عدد الطلبات المطلوب تعديلها"
FIELDS["Number of Split Expenses"] = "عدد النفقات المقسّمة"
FIELDS["Number of Tasks"] = "عدد المهام"
FIELDS["Number of accrued days since the last carryover"] = \
    "عدد الأيام المستحقة منذ آخر ترحيل"
FIELDS["Number of assigned opportunities"] = "عدد الفرص المعيّنة"
FIELDS["Number of timesheets"] = "عدد الجداول الزمنية"
FIELDS["OdooBot Status"] = "حالة OdooBot"
FIELDS["Odoobot Failed"] = "فشل OdooBot"
FIELDS["Off Cycle Invisible"] = "خارج الدورة مخفي"
FIELDS["Old Unit Cost"] = "تكلفة الوحدة السابقة"
FIELDS["Old Value"] = "القيمة السابقة"
FIELDS["Open Button Style"] = "نمط زر الفتح"
FIELDS["Open Installments"] = "الأقساط المفتوحة"
FIELDS["Open Installments Preview"] = "معاينة الأقساط المفتوحة"
FIELDS["Open Task Count"] = "عدد المهام المفتوحة"
FIELDS["Optional Categories"] = "فئات اختيارية"
FIELDS["Optional on"] = "اختياري على"
FIELDS["Order Line Name"] = "اسم بند الأمر"
FIELDS["Order Partner"] = "شريك الأمر"
FIELDS["Origin Company"] = "الشركة الأصل"
FIELDS["Origin Po"] = "أمر الشراء الأصل"
FIELDS["Original Asset"] = "الأصل الأساسي"
FIELDS["Original Move Lines Count"] = "عدد بنود القيد الأصلية"
FIELDS["Originator Bank Transaction"] = "الحركة البنكية المصدر"
FIELDS["Outermost Result Package"] = "الحزمة الخارجية للنتيجة"
FIELDS["Outlook Access Token"] = "رمز وصول Outlook"
FIELDS["Outlook Client Secret"] = "السر السري لعميل Outlook"
FIELDS["Output Leave"] = "إجازة مخرجة"
FIELDS["Owned Calendar"] = "التقويم المملوك"
FIELDS["PDF File"] = "ملف PDF"
FIELDS["PEPPOL Invoicing"] = "الفوترة عبر PEPPOL"
FIELDS["PEPPOL eligible"] = "مؤهل لـ PEPPOL"
FIELDS["PIN"] = "الرقم السري PIN"
FIELDS["POs to Confirm"] = "أوامر شراء بانتظار التأكيد"
FIELDS["Package Size"] = "حجم الحزمة"
FIELDS["Paper Size"] = "حجم الورق"
FIELDS["Parent Configuration"] = "التهيئة الأم"
FIELDS["Parent Session"] = "الجلسة الأم"
FIELDS["Parent is a Premium Pay"] = "الأصل أجر إضافي"
FIELDS["Partners Website Page"] = "صفحة الشركاء على الموقع"
FIELDS["Path (or glob pattern)"] = "المسار (أو نمط glob)"
FIELDS["Pause auto assignment"] = "إيقاف التعيين التلقائي"
FIELDS["Pay Later Label"] = "تسمية الدفع لاحقًا"
FIELDS["Pay Now Label"] = "تسمية الدفع الآن"
FIELDS["Pay Structures"] = "هياكل الأجور"
FIELDS["Payload"] = "الحِمل"
FIELDS["Payment Data Count"] = "عدد بيانات الدفع"
FIELDS["Payment Tolerance"] = "هامش تسامح الدفع"
FIELDS["Payment Tolerance Type"] = "نوع هامش تسامح الدفع"
FIELDS["Payroll Closing Date"] = "تاريخ إغلاق الرواتب"
FIELDS["Payroll Config"] = "تهيئة الرواتب"
FIELDS["Payroll Configurations"] = "تهيئات الرواتب"
FIELDS["Payroll Options"] = "خيارات الرواتب"
FIELDS["Payslip Adjustment Count"] = "عدد تسويات قسيمة الراتب"
FIELDS["Payslip Adjustment count"] = "عدد تسويات قسيمة الراتب"
FIELDS["Payslip Adjustments"] = "تسويات قسائم الرواتب"
FIELDS["Payslip State"] = "حالة قسيمة الراتب"
FIELDS["Payslips With Errors"] = "قسائم رواتب بها أخطاء"
FIELDS["Payslips With Warnings"] = "قسائم رواتب بها تنبيهات"
FIELDS["Payslips to Include"] = "قسائم الرواتب المطلوب تضمينها"
FIELDS["Pending Updates"] = "تحديثات معلّقة"
FIELDS["Percentage of Hourly Rate"] = "نسبة من الأجر بالساعة"
FIELDS["Period Stop"] = "نهاية الفترة"
FIELDS["Personal Stages"] = "المراحل الشخصية"
FIELDS["Phone Formatted"] = "الهاتف المنسّق"
FIELDS["Phone Sanitized"] = "الهاتف المصحّح"
FIELDS["Placeholder Count"] = "عدد العناصر البديلة"
FIELDS["Plain Discount"] = "خصم بسيط"
FIELDS["Plan To Change Vehicle"] = "خطة تغيير المركبة"
FIELDS["Planning Overlap"] = "تعارض في التخطيط"
FIELDS["Pol"] = "بند أمر الشراء"
FIELDS["Poll"] = "استطلاع"
FIELDS["Poll End Dt"] = "تاريخ انتهاء الاستطلاع"
FIELDS["Poll Question"] = "سؤال الاستطلاع"
FIELDS["Portal Effective Hours"] = "الساعات الفعلية في البوابة"
FIELDS["Portal Progress"] = "التقدّم في البوابة"
FIELDS["Portal Remaining Hours"] = "الساعات المتبقية في البوابة"
FIELDS["Portal Subtask Effective Hours"] = \
    "الساعات الفعلية للمهام الفرعية في البوابة"
FIELDS["Portal Timesheet"] = "الجدول الزمني في البوابة"
FIELDS["Portal Total Hours Spent"] = "إجمالي الساعات المنقضية في البوابة"
FIELDS["Portal User Names"] = "أسماء مستخدمي البوابة"
FIELDS["Precision"] = "الدقة"
FIELDS["Premium Pay"] = "الأجر الإضافي"
FIELDS["Premium Pay Categories"] = "فئات الأجر الإضافي"
FIELDS["Prepaid Expense"] = "مصروف مدفوع مقدمًا"
FIELDS["Prepayment"] = "دفعة مقدمة"
FIELDS["Previously Bought By Customer"] = "اشتراه العميل سابقًا"
FIELDS["Price Description"] = "وصف السعر"
FIELDS["Price Difference Account Active"] = "حساب فرق السعر نشط"
FIELDS["Primary Calendar"] = "التقويم الأساسي"
FIELDS["Primary Payment Methods"] = "طرق الدفع الأساسية"
FIELDS["Print Packaging"] = "طباعة التعبئة"
FIELDS["Print With Price"] = "الطباعة مع السعر"
FIELDS["Privacy Placeholder"] = "نص الخصوصية البديل"
FIELDS["Private Phone Formatted"] = "الهاتف الخاص المنسّق"
FIELDS["Private Phone Sanitized"] = "الهاتف الخاص المصحّح"
FIELDS["Processed Amount"] = "المبلغ المعالج"
FIELDS["Product Uom"] = "وحدة قياس المنتج"
FIELDS["Product Uom Qty To Invoice"] = "الكمية بوحدة المنتج للفوترة"
FIELDS["Production WIP Account"] = "حساب الإنتاج تحت التشغيل"
FIELDS["Production WIP Overhead Account"] = "حساب أعباء الإنتاج تحت التشغيل"
FIELDS["Professional Expense Deductibility Percentage"] = \
    "نسبة خصم المصروفات المهنية"
FIELDS["Profile Query"] = "استعلام قياس الأداء"
FIELDS["Progress Percentage"] = "نسبة التقدّم"
FIELDS["Project Allow Milestones"] = "المشروع يسمح بالمراحل"
FIELDS["Project Count"] = "عدد المشاريع"
FIELDS["Project Customer"] = "عميل المشروع"
FIELDS["Project Plan"] = "خطة المشروع"
FIELDS["Project Required"] = "المشروع مطلوب"
FIELDS["Project Shared"] = "المشروع مشترك"
FIELDS["Project Template Warning"] = "تنبيه قالب المشروع"
FIELDS["Project Warning"] = "تنبيه المشروع"

SKIP |= {
    'Gelato',
    'AvaTax',
    'Cloudflare Turnstile',
    "Lorsqu'un pancake prend l'avion à destination de Toronto et qu'il fait une escale technique à St Claude, on dit:",
}
FIELDS["Project in Overtime"] = "مشروع متجاوز للوقت"
FIELDS["Promised Date"] = "التاريخ الموعود"
FIELDS["Prompt Custom"] = "موجّه مخصص"
FIELDS["Property Selection"] = "اختيار الخاصية"
FIELDS["Property to Update"] = "الخاصية المطلوب تحديثها"
FIELDS["Provider Type"] = "نوع المزوّد"
FIELDS["Punycode Domain"] = "النطاق بترميز Punycode"
FIELDS["Purchase Alternative"] = "بديل الشراء"
FIELDS["Purchase Group"] = "مجموعة الشراء"
FIELDS["Purchase Matched Ratio"] = "نسبة مطابقة الشراء"
FIELDS["Purchase Matching Issue Msg"] = "رسالة مشكلة مطابقة الشراء"
FIELDS["Purchase Vendor Bill"] = "فاتورة المورّد"
FIELDS["Python Method"] = "دالة Python"
FIELDS["Qty Overage"] = "تجاوز الكمية"
FIELDS["Qty not invoiced"] = "الكمية غير المفوترة"
FIELDS["Quantity Period"] = "فترة الكمية"
FIELDS["Query"] = "الاستعلام"
FIELDS["Query Plan"] = "خطة الاستعلام"
FIELDS["Query Preview"] = "معاينة الاستعلام"
FIELDS["Rate String"] = "المعدل كنص"
FIELDS["Rating Request Deadline"] = "الموعد النهائي لطلب التقييم"
FIELDS["Reached Milestones"] = "المراحل المُدركة"
FIELDS["Readonly Timesheet"] = "جدول زمني للقراءة فقط"
FIELDS["Readonly Tool"] = "أداة للقراءة فقط"
FIELDS["Real Cost"] = "التكلفة الفعلية"
FIELDS["Real Cost Ratio"] = "نسبة التكلفة الفعلية"
FIELDS["Receipt Status"] = "حالة الاستلام"
FIELDS["Recipient Account"] = "حساب المستلم"
FIELDS["Recipient Cc Names"] = "أسماء مستلمي النسخة"
FIELDS["Recipient Names"] = "أسماء المستلمين"
FIELDS["Recipients (Cc)"] = "المستلمون (نسخة)"
FIELDS["Recipients (To)"] = "المستلمون (إلى)"
FIELDS["Recipients Cc"] = "مستلمو النسخة"
FIELDS["Recipients To"] = "المستلمون إلى"
FIELDS["Reconciled Bank Transactions"] = "الحركات البنكية المسوّاة"
FIELDS["Record embedding ids"] = "تضمينات السجل"
FIELDS["Recording Started By"] = "بدأ التسجيل"
FIELDS["Recording Upload Pending"] = "رفع التسجيل معلّق"
FIELDS["Recovery Account"] = "حساب الاسترداد"
FIELDS["Recurrence Choice"] = "خيار التكرار"
FIELDS["Recurrence End Condition"] = "شرط انتهاء التكرار"
FIELDS["Recurrence End Date"] = "تاريخ انتهاء التكرار"
FIELDS["Recurrences"] = "التكرارات"
FIELDS["Recurrency Excluded Occurences"] = "التكرارات المستثناة"
FIELDS["Recurrency Type"] = "نوع التكرار"
FIELDS["Redirect Uri"] = "رابط إعادة التوجيه"
FIELDS["Redirect Uris"] = "روابط إعادة التوجيه"
FIELDS["Reference Calendar"] = "التقويم المرجعي"
FIELDS["Reinvoice to"] = "إعادة الفوترة إلى"
FIELDS["Related Salary Rules"] = "قواعد الراتب المرتبطة"
FIELDS["Related Views"] = "العروض المرتبطة"
FIELDS["Related employee (public)"] = "الموظف المرتبط (عام)"
FIELDS["Related employees from all companies"] = "الموظفون المرتبطون من كل الشركات"
FIELDS["Relation Model Field"] = "حقل نموذج العلاقة"
FIELDS["Remaining Hours Percentage"] = "نسبة الساعات المتبقية"
FIELDS["Reminder Level"] = "مستوى التذكير"
FIELDS["Reminder Timing"] = "توقيت التذكير"
FIELDS["Replenish Frequency"] = "تكرار إعادة التعبئة"
FIELDS["Replenishment Horizon"] = "أفق إعادة التعبئة"
FIELDS["Reply To Address"] = "عنوان الردّ"
FIELDS["Request Context"] = "سياق الطلب"
FIELDS["Request Date Hour From"] = "ساعة بداية الطلب"
FIELDS["Request Date Hour To"] = "ساعة نهاية الطلب"
FIELDS["Request Guest"] = "ضيف الطلب"
FIELDS["Request Payload"] = "حِمل الطلب"
FIELDS["Request Round"] = "دورة الطلب"
FIELDS["Request Round Limit"] = "حد دورات الطلب"
FIELDS["Request User"] = "مستخدم الطلب"
FIELDS["Request Uuid"] = "المعرّف الفريد للطلب"
FIELDS["Request Webhook Secret"] = "سر خطّاف الطلب"
FIELDS["Requested Action"] = "الإجراء المطلوب"
FIELDS["Requires Allocation"] = "يتطلب تخصيصًا"
FIELDS["Requires vehicle"] = "يتطلب مركبة"
FIELDS["Res"] = "السجل"
FIELDS["Res Access"] = "صلاحية السجل"
FIELDS["Res Access Create"] = "صلاحية إنشاء السجل"
FIELDS["Res Access Read"] = "صلاحية قراءة السجل"
FIELDS["Res Access Unlink"] = "صلاحية حذف السجل"
FIELDS["Res Access Write"] = "صلاحية تعديل السجل"
FIELDS["Resource Calendar Attendance"] = "حضور تقويم الموارد"
FIELDS["Responsible Role"] = "دور المسؤول"
FIELDS["Resume Token"] = "رمز الاستئناف"
FIELDS["Return Reason"] = "سبب الإرجاع"
FIELDS["Return Validity Days"] = "أيام صلاحية الإرجاع"
FIELDS["Returns Bank Account"] = "الحساب البنكي للإرجاعات"
FIELDS["Review State"] = "حالة المراجعة"
FIELDS["Round at which the rule is computed"] = "الدورة التي تُحسب فيها القاعدة"
FIELDS["Rule Type"] = "نوع القاعدة"
FIELDS["Running Contracts"] = "العقود السارية"
FIELDS["SEPA Credit Transfer / ISO20022"] = "التحويل الدائن SEPA / ISO20022"
FIELDS["SFU Client Bundle"] = "حزمة عميل SFU"
FIELDS["SIC Group"] = "مجموعة SIC"
FIELDS["SMTP Port"] = "منفذ SMTP"
FIELDS["SMTP Server"] = "خادم SMTP"
FIELDS["Salary Benefits"] = "مزايا الراتب"
FIELDS["Salary Rate"] = "معدل الراتب"
FIELDS["Salary Rule Warning"] = "تنبيه قاعدة الراتب"
FIELDS["Sale Line Display Name"] = "اسم بند البيع المعروض"
FIELDS["Sale Order Amount Total"] = "إجمالي مبلغ أمر البيع"
FIELDS["Sale Order Line Count"] = "عدد بنود أمر البيع"
FIELDS["Sale line/Employee map"] = "ربط بند البيع بالموظف"
FIELDS["Sales Price (EUR)"] = "سعر البيع (يورو)"
FIELDS["Sample Dashboard File Path"] = "مسار ملف لوحة البيانات التجريبية"
FIELDS["Saturdays"] = "أيام السبت"
FIELDS["Save As Attachment"] = "الحفظ كمرفق"
FIELDS["Scraper Batch"] = "دفعة الاستخراج"
FIELDS["Scraper Result"] = "نتيجة الاستخراج"
FIELDS["Second Day"] = "اليوم الثاني"
FIELDS["Second Month"] = "الشهر الثاني"
FIELDS["Second Month Day"] = "يوم الشهر الثاني"
FIELDS["Section Quantity"] = "كمية القسم"
FIELDS["Section Unit of Measure"] = "وحدة قياس القسم"
FIELDS["Sector"] = "القطاع"
FIELDS["Select Time Type"] = "اختيار نوع الوقت"
FIELDS["Selectable in Time Off"] = "قابل للاختيار في الإجازات"
FIELDS["Selectable in Working Schedule"] = "قابل للاختيار في جدول العمل"
FIELDS["Selected Attachments"] = "المرفقات المحددة"
FIELDS["Selected By Self"] = "اختاره بنفسه"
FIELDS["Selected Payroll Structure"] = "هيكل الرواتب المحدد"
FIELDS["Send Method"] = "طريقة الإرسال"
FIELDS["Serialized Formulas Dict"] = "قاموس المعادلات المسلسل"
FIELDS["Serialized Options"] = "الخيارات المسلسلة"
FIELDS["Service Line Count"] = "عدد بنود الخدمة"
FIELDS["Service Packs"] = "حزم الخدمات"
FIELDS["Service Upsell Threshold Ratio"] = "نسبة حد البيع الإضافي للخدمة"
FIELDS["Services & Materials"] = "الخدمات والمواد"
FIELDS["Session identifier"] = "معرّف الجلسة"
FIELDS["Set Excess to"] = "تعيين الفائض إلى"
FIELDS["Shopee Sync"] = "مزامنة Shopee"
FIELDS["Should Replenish"] = "يجب إعادة التعبئة"
FIELDS["Show Activities in Calendar"] = "عرض الأنشطة في التقويم"
FIELDS["Show Allocation Button"] = "عرض زر التخصيص"
FIELDS["Show Assignment Max"] = "عرض الحد الأقصى للتعيين"
FIELDS["Show Birthday To Employees"] = "عرض تاريخ الميلاد للموظفين"
FIELDS["Show Create Project Button"] = "عرض زر إنشاء مشروع"
FIELDS["Show Hours Recorded Button"] = "عرض زر الساعات المسجلة"
FIELDS["Show Package Capacity"] = "عرض سعة الحزمة"
FIELDS["Show Portal Timesheets"] = "عرض الجداول الزمنية في البوابة"
FIELDS["Show Project Button"] = "عرض زر المشروع"
FIELDS["Show Project on Dashboard"] = "عرض المشروع في لوحة البيانات"
FIELDS["Show Rating Active"] = "عرض التقييم نشط"
FIELDS["Show Ratings"] = "عرض التقييمات"
FIELDS["Show Receive Button"] = "عرض زر الاستلام"
FIELDS["Show Reserve Button"] = "عرض زر الحجز"
FIELDS["Show Return Picking Type"] = "عرض نوع إذن الإرجاع"
FIELDS["Show Ship Button"] = "عرض زر الشحن"
FIELDS["Show Simple Wizard"] = "عرض المعالج المبسّط"
FIELDS["Show Transition Mode"] = "عرض وضع الانتقال"
FIELDS["Show Vat Balance"] = "عرض رصيد القيمة المضافة"
FIELDS["Show Warning Missing Vat Number"] = "تنبيه عند غياب الرقم الضريبي"
FIELDS["Show agent steps"] = "عرض خطوات الوكيل"
FIELDS["Show in Portal"] = "العرض في البوابة"
FIELDS["Show in extra info section"] = "العرض في قسم المعلومات الإضافية"
FIELDS["Show lot_id"] = "عرض رقم التشغيلة"
FIELDS["Show lot_name"] = "عرض اسم التشغيلة"
FIELDS["Show return button"] = "عرض زر الإرجاع"
FIELDS["Shown in Filters List"] = "يظهر في قائمة المرشحات"
FIELDS["Side Activity"] = "نشاط جانبي"
FIELDS["Signed Delay"] = "التأخير الموقّع"
FIELDS["Sim Card Name"] = "اسم شريحة الاتصال"
FIELDS["Sms Type"] = "نوع الرسالة النصية"
FIELDS["Snapshots"] = "اللقطات"
FIELDS["Snoozed Until"] = "مؤجل حتى"
FIELDS["Source Leave"] = "الإجازة المصدر"
FIELDS["Source is a folder"] = "المصدر مجلد"
FIELDS["Split Legal Name"] = "تقسيم الاسم القانوني"
FIELDS["Spreadsheet Image"] = "صورة الجدول الحسابي"
FIELDS["Stages Active"] = "المراحل نشطة"
FIELDS["Start (ms)"] = "البداية (مللي ثانية)"
FIELDS["Start Count"] = "عدد مرات البدء"
FIELDS["Start Message"] = "رسالة البداية"
FIELDS["Start Type"] = "نوع البداية"
FIELDS["Start of Service"] = "بداية الخدمة"
FIELDS["Started Poll"] = "استطلاع بدأ"
FIELDS["Stat Extra Time Value"] = "قيمة إحصاء الوقت الإضافي"
FIELDS["Stat Success Rate"] = "معدل النجاح"
FIELDS["Stat Timesheet Value"] = "قيمة إحصاء الجدول الزمني"
FIELDS["Statement Line Attachment"] = "مرفق بند كشف الحساب"
FIELDS["Stock Journal"] = "يومية المخزون"
FIELDS["Stock Valuation Account Active"] = "حساب تقييم المخزون نشط"
FIELDS["Stock Variation Account"] = "حساب تغيّر المخزون"
FIELDS["Stock Variation Account Active"] = "حساب تغيّر المخزون نشط"
FIELDS["Stock move lines"] = "بنود حركة المخزون"
FIELDS["Stock moves"] = "حركات المخزون"
FIELDS["Storno accounting"] = "محاسبة القيود العكسية"
FIELDS["Strategy"] = "الاستراتيجية"
FIELDS["Striked"] = "مشطوب"
FIELDS["Structure Domain"] = "نطاق الهيكل"
FIELDS["Sub-task Count"] = "عدد المهام الفرعية"
FIELDS["Sub-tasks Allocated Time"] = "الوقت المخصص للمهام الفرعية"
FIELDS["Subject Placeholder"] = "نص الموضوع البديل"
FIELDS["Subject Preview"] = "معاينة الموضوع"
FIELDS["Subordinates"] = "المرؤوسون"
FIELDS["Subtask Completion Percentage"] = "نسبة إنجاز المهام الفرعية"
FIELDS["Suggested Next Activity"] = "النشاط التالي المقترح"
FIELDS["Sundays"] = "أيام الأحد"
FIELDS["Supporting Document Expected"] = "مستند مؤيد مطلوب"
FIELDS["Supports Ai"] = "يدعم الذكاء الاصطناعي"
FIELDS["Surcharge"] = "رسم إضافي"
FIELDS["Table Design"] = "تصميم الجدول"
FIELDS["Task Completion Percentage"] = "نسبة إنجاز المهمة"
FIELDS["Task Count"] = "عدد المهام"
FIELDS["Task Warning"] = "تنبيه المهمة"
FIELDS["Tasks associated with this sale"] = "المهام المرتبطة بهذه المبيعة"
FIELDS["Tax Closing Account Placeholder"] = "الحساب البديل لإغلاق الضريبة"
FIELDS["Tax Closing Rounding Loss Account"] = "حساب خسارة تقريب إغلاق الضريبة"
FIELDS["Tax Closing Rounding Profit Account"] = "حساب ربح تقريب إغلاق الضريبة"
FIELDS["Technical Usage"] = "الاستخدام التقني"
FIELDS["Technicians"] = "الفنيون"
FIELDS["Template Id"] = "معرّف القالب"
FIELDS["Test Data"] = "بيانات الاختبار"
FIELDS["The ID of a linked record."] = "معرّف السجل المرتبط."
FIELDS["The model of a linked record"] = "نموذج السجل المرتبط"
FIELDS["The number of days on previous carryover date"] = \
    "عدد الأيام في تاريخ الترحيل السابق"
FIELDS["This batch is a wave"] = "هذه الدفعة موجة"
FIELDS["Threshold Operator"] = "معامل الحد"
FIELDS["Thursdays"] = "أيام الخميس"
FIELDS["Time Rule"] = "قاعدة الوقت"
FIELDS["Time Rule Time Range"] = "المدى الزمني لقاعدة الوقت"
FIELDS["Time Types Count"] = "عدد أنواع الوقت"
FIELDS["Timeout At"] = "ينتهي المهلة في"
FIELDS["Timer Last Pause"] = "آخر إيقاف للمؤقّت"
FIELDS["Timer Start"] = "بداية المؤقّت"
FIELDS["Timesheet Encode Uom"] = "وحدة إدخال الجدول الزمني"
FIELDS["Timesheet Percentage"] = "نسبة الجدول الزمني"
FIELDS["Timesheet Show Leaderboard"] = "عرض ترتيب الجداول الزمنية"
FIELDS["Timesheet activities"] = "أنشطة الجداول الزمنية"
FIELDS["Timesheets Assistant"] = "مساعد الجداول الزمنية"
FIELDS["Title of Card"] = "عنوان البطاقة"
FIELDS["Title only"] = "العنوان فقط"
FIELDS["To Order to Reach Max"] = "المطلوب طلبه للوصول إلى الحد الأقصى"
FIELDS["Today Location Name"] = "اسم موقع اليوم"
FIELDS["Token Count"] = "عدد الرموز"
FIELDS["Token Map Box"] = "رمز Map Box"
FIELDS["Tool call waiting on the client"] = "استدعاء أداة بانتظار العميل"
FIELDS["Total All Due Abs"] = "إجمالي المستحق المطلق"
FIELDS["Total Due Currency Followup"] = "إجمالي المستحق بعملة المتابعة"
FIELDS["Total Due Followup"] = "إجمالي المستحق في المتابعة"
FIELDS["Total Employee"] = "إجمالي الموظفين"
FIELDS["Total Overdue Currency Followup"] = "إجمالي المتأخر بعملة المتابعة"
FIELDS["Total Rounding"] = "إجمالي التقريب"
FIELDS["Total amount of invoice in words"] = "إجمالي مبلغ الفاتورة كتابةً"
FIELDS["Total amount of time (in the proper unit) recorded in the project, rounded to the unit."] = \
    "إجمالي الوقت المسجّل في المشروع (بالوحدة المناسبة)، مقرّبًا إلى الوحدة."
FIELDS["Traces Async"] = "التتبّع غير المتزامن"
FIELDS["Tracking Method"] = "طريقة التتبّع"
FIELDS["Transaction Uuid"] = "المعرّف الفريد للحركة"
FIELDS["Transcript (VTT)"] = "النص المكتوب (VTT)"
FIELDS["Transcription Error Count"] = "عدد أخطاء التحويل إلى نص"
FIELDS["Transcription Error Msg"] = "رسالة خطأ التحويل إلى نص"
FIELDS["Transcription Locked Until"] = "التحويل إلى نص مقفل حتى"
FIELDS["Transcription State"] = "حالة التحويل إلى نص"
FIELDS["Transition Mode"] = "وضع الانتقال"
FIELDS["Trimmed by Time Rule"] = "مقتطع بقاعدة الوقت"
FIELDS["Tuesdays"] = "أيام الثلاثاء"
FIELDS["UBL/CII File"] = "ملف UBL/CII"
FIELDS["UBL/CII Filename"] = "اسم ملف UBL/CII"
FIELDS["URI"] = "الرابط URI"
FIELDS["URL Code"] = "رمز الرابط"
FIELDS["URL Payloads"] = "أحمال الرابط"
FIELDS["UTM Reference"] = "مرجع الحملة"
FIELDS["Ubl Cii Requires Exemption Reason"] = "UBL/CII يتطلب سبب الإعفاء"
FIELDS["Unfulfilled Orders"] = "الأوامر غير المنفّذة"
FIELDS["Unpaid Payslips Description"] = "وصف قسائم الرواتب غير المدفوعة"
FIELDS["Unpaid slips"] = "القسائم غير المدفوعة"
FIELDS["Unreconciled On"] = "غير مسوّى في"
FIELDS["Unsplash Image Library"] = "مكتبة صور Unsplash"
FIELDS["Untaxed Amount Delivered"] = "المبلغ المسلّم قبل الضريبة"
FIELDS["Update Count"] = "عدد التحديثات"
FIELDS["Use Call Server"] = "استخدام خادم المكالمات"
FIELDS["Use Custom SFU Bundle"] = "استخدام حزمة SFU مخصصة"
FIELDS["Use Google Translate API"] = "استخدام واجهة ترجمة Google"
FIELDS["Use Klipy API"] = "استخدام واجهة Klipy"
FIELDS["User Agent"] = "وكيل المستخدم"
FIELDS["User Has Access to Benefits"] = "للمستخدم صلاحية على المزايا"
FIELDS["User Ids Count"] = "عدد المستخدمين"
FIELDS["User Instructions"] = "إرشادات المستخدم"
FIELDS["User Names"] = "أسماء المستخدمين"
FIELDS["User Timer"] = "مؤقّت المستخدم"
FIELDS["User sessions"] = "جلسات المستخدمين"
FIELDS["Usual work hours"] = "ساعات العمل المعتادة"
FIELDS["VAT number validation with VIES"] = "التحقق من الرقم الضريبي عبر VIES"
FIELDS["Valid Work Entry Type"] = "نوع قيد العمل الصحيح"
FIELDS["Validate Button Style"] = "نمط زر التصديق"
FIELDS["Var %"] = "التغيّر %"
FIELDS["Var N-1"] = "التغيّر عن السنة السابقة"
FIELDS["Variant Attribute Value"] = "قيمة خاصية المتغيّر"
FIELDS["Variant Ledger Names"] = "أسماء دفاتر المتغيّر"
FIELDS["Variant Status"] = "حالة المتغيّر"
FIELDS["Variation Account"] = "حساب التغيّر"
FIELDS["Variation Account Active"] = "حساب التغيّر نشط"
FIELDS["Vat Balance"] = "رصيد القيمة المضافة"
FIELDS["Vehicle Log Service"] = "سجل خدمة المركبة"
FIELDS["Vendor Incoterm"] = "شرط التسليم للمورّد"
FIELDS["Vendor Incoterm Location"] = "موقع شرط التسليم للمورّد"
FIELDS["Verify VAT Numbers"] = "التحقق من الأرقام الضريبية"
FIELDS["Verify VAT Numbers with VIES"] = "التحقق من الأرقام الضريبية عبر VIES"
FIELDS["Visible To"] = "مرئي لـ"
FIELDS["Vote Percentage"] = "نسبة التصويت"
FIELDS["Warning Domain"] = "نطاق التنبيه"
FIELDS["Warning Employee Rate"] = "تنبيه معدل الموظف"
FIELDS["Warning Messages"] = "رسائل التنبيه"
FIELDS["Warning Offset (Days)"] = "مهلة التنبيه (أيام)"
FIELDS["Warning Sub Assets"] = "تنبيه الأصول الفرعية"
FIELDS["Wave Locations"] = "مواقع الموجة"
FIELDS["Wave Product Categories"] = "فئات منتجات الموجة"
FIELDS["Webhook Fields"] = "حقول الخطّاف"
FIELDS["Webhook URL"] = "رابط الخطّاف"
FIELDS["Wednesdays"] = "أيام الأربعاء"
FIELDS["Week Starts On"] = "الأسبوع يبدأ في"
FIELDS["WhatsApp Confirmation"] = "تأكيد واتساب"
FIELDS["Winning Option"] = "الخيار الفائز"
FIELDS["Work Entry Type Increases Duration"] = "نوع قيد العمل يزيد المدة"
FIELDS["Work Phone Formatted"] = "هاتف العمل المنسّق"
FIELDS["Work Phone Sanitized"] = "هاتف العمل المصحّح"
FIELDS["Worked Paid Days"] = "أيام العمل المدفوعة"
FIELDS["Worked Paid Hours"] = "ساعات العمل المدفوعة"
FIELDS["Working File Sheet"] = "ورقة ملف العمل"
FIELDS["Working Hours Mode"] = "وضع ساعات العمل"
FIELDS["Writable Calendar"] = "تقويم قابل للتعديل"
FIELDS["Yearly Cost"] = "التكلفة السنوية"
FIELDS["Yearly Day"] = "اليوم السنوي"
FIELDS["Yearly Gain"] = "المكسب السنوي"
FIELDS["Yearly Month"] = "الشهر السنوي"
FIELDS["Zip Code"] = "الرمز البريدي"
FIELDS["json representation of the event"] = "تمثيل الحدث بصيغة JSON"
FIELDS["payroll config"] = "تهيئة الرواتب"

# Export artifacts (a raw field name, not a label) and product names.
SKIP |= {
    '__default__',
    'allowed_payslips',
    'headcount_id',
    'shipping_volume',
    'shipping_weight',
    'stock.putaway.rule',
    'stock_move_id',
    'team_count',
    'work_permit_name',
    'reCAPTCHA',
    'Speedscope',
}

# Manufacturing and quality - installed in the aluminium and kitchens
# companies, not in contracting.
ACTIONS["Planning by Workcenter"] = "التخطيط حسب مركز العمل"
ACTIONS["Post WIP Accounting Entry"] = "نشر قيد الإنتاج تحت التشغيل"
ACTIONS["Used in BoM"] = "مستخدم في قائمة المواد"
MODELS["Depreciation Models for Assets"] = "نماذج إهلاك الأصول"
MODELS["Finished Product Label Layout"] = "تنسيق ملصق المنتج التام"
MODELS["Journal item to be created when posting WIP journal entry"] = \
    "بند اليومية الذي يُنشأ عند نشر قيد الإنتاج تحت التشغيل"
MODELS["Quality Check Label Layout"] = "تنسيق ملصق فحص الجودة"
MODELS["Wizard for warning about mismatching expected vs actual component consumption quantities for MOs"] = \
    "معالج التنبيه عند اختلاف كميات استهلاك المكوّنات المتوقعة عن الفعلية في أوامر التصنيع"
MODELS["Wizard to post Manufacturing WIP journal entry"] = \
    "معالج نشر قيد يومية الإنتاج تحت التشغيل"
MODELS["Workorder Productivity Loss Type"] = "نوع فقد إنتاجية أمر العمل"
FIELDS["Active Workcenter"] = "مركز العمل النشط"
FIELDS["Additional Notes"] = "ملاحظات إضافية"
FIELDS["Allowed Bom Line"] = "بند قائمة المواد المسموح"
FIELDS["Apply to"] = "يُطبّق على"
FIELDS["Auto Confirm Production"] = "تأكيد الإنتاج تلقائيًا"
FIELDS["Batch Size Value"] = "قيمة حجم الدفعة"
FIELDS["Bom Count"] = "عدد قوائم المواد"
FIELDS["Bom Line"] = "بند قائمة المواد"
FIELDS["Component Count"] = "عدد المكوّنات"
FIELDS["Continuous Production"] = "إنتاج متصل"
FIELDS["Count of linked backorders"] = "عدد الأوامر المتأخرة المرتبطة"
FIELDS["Custom Operation Dependencies"] = "تبعيات العمليات المخصصة"
FIELDS["Days to prepare"] = "أيام التحضير"
FIELDS["Decoration Dates"] = "تواريخ التشطيب"
FIELDS["Expected Operation Cost / Unit"] = "تكلفة العملية المتوقعة / الوحدة"
FIELDS["Expected Work Center Cost / Unit"] = "تكلفة مركز العمل المتوقعة / الوحدة"
FIELDS["Extra Cost"] = "تكلفة إضافية"
FIELDS["Has conflicts"] = "به تعارضات"
FIELDS["Has planning issues"] = "به مشاكل تخطيط"
FIELDS["Is Due Today"] = "مستحق اليوم"
FIELDS["Is Planned"] = "مخطط"
FIELDS["Lot/SN Label Format"] = "تنسيق ملصق التشغيلة/الرقم التسلسلي"
FIELDS["Move Raw Line"] = "بند حركة المواد الخام"
FIELDS["Number of all generated MO"] = "عدد أوامر التصنيع المُولَّدة"
FIELDS["Number of done all generated MO"] = "عدد أوامر التصنيع المُولَّدة المنجزة"
FIELDS["Previous Date Start"] = "تاريخ البداية السابق"
FIELDS["Product Label Format"] = "تنسيق ملصق المنتج"
FIELDS["Production Count"] = "عدد أوامر الإنتاج"
FIELDS["Qty Failed"] = "الكمية الراسبة"
FIELDS["Quality Check Count"] = "عدد فحوص الجودة"
FIELDS["Quality Rate"] = "معدل الجودة"
FIELDS["Relevant WIP MOs"] = "أوامر التصنيع تحت التشغيل ذات الصلة"
FIELDS["Remaining Working Time"] = "وقت العمل المتبقي"
FIELDS["Subassembly Count"] = "عدد التجميعات الفرعية"
FIELDS["Supplier Count"] = "عدد المورّدين"
FIELDS["Total Component Cost / Unit"] = "إجمالي تكلفة المكوّنات / الوحدة"
FIELDS["Total Cost / Unit"] = "إجمالي التكلفة / الوحدة"
FIELDS["Total Employee Cost / Unit"] = "إجمالي تكلفة العمالة / الوحدة"
FIELDS["Total Operation Cost"] = "إجمالي تكلفة العمليات"
FIELDS["Total Operation Cost / Unit"] = "إجمالي تكلفة العمليات / الوحدة"
FIELDS["Total Work Center Cost"] = "إجمالي تكلفة مراكز العمل"
FIELDS["Total Work Center Cost / Unit"] = "إجمالي تكلفة مراكز العمل / الوحدة"
FIELDS["Visual Pre-generated Lot"] = "تشغيلة مُولَّدة مسبقًا مرئية"
FIELDS["WIP Account"] = "حساب الإنتاج تحت التشغيل"
FIELDS["WIP Account Active"] = "حساب الإنتاج تحت التشغيل نشط"
FIELDS["WIP Journal Entry Count"] = "عدد قيود الإنتاج تحت التشغيل"
FIELDS["WIP Overhead Account"] = "حساب أعباء الإنتاج تحت التشغيل"
FIELDS["WIP Overhead Account Active"] = "حساب أعباء الإنتاج تحت التشغيل نشط"
FIELDS["WIP accounting lines"] = "بنود محاسبة الإنتاج تحت التشغيل"
FIELDS["WIP accounting wizard"] = "معالج محاسبة الإنتاج تحت التشغيل"
FIELDS["Wip Move"] = "حركة الإنتاج تحت التشغيل"
FIELDS["Workorder Properties"] = "خصائص أمر العمل"

SKIP |= {'employee_cost'}  # export artifact, not a label


# ---------------------------------------------------------------------------
# Identifiers matched by shape rather than listed one by one.
#
# A selection value is often not a phrase at all: an IANA timezone, an EU VAT
# exemption code, a paper size with its dimensions, a day-count convention, a
# country's own tax-identifier scheme, a technical model or field-type name.
# Translating these does not make the system more Arabic, it breaks it -
# `Africa/Abidjan` is the value timezone selection matches on, and there are
# 585 of them in one dropdown.
#
# `skips(term)` is the one place that decides. It answers "is this an
# identifier rather than something a person reads as words".
# ---------------------------------------------------------------------------

import re as _re

SKIP_PATTERNS = (
    # IANA timezones: the stored value, not a label. 585 of them.
    r'^(Africa|America|Antarctica|Arctic|Asia|Atlantic|Australia|Brazil|Canada'
    r'|Chile|Etc|Europe|Indian|Mexico|Pacific|US)/',
    r'^(GMT|UTC|UCT|Zulu|CET|EET|MET|WET|EST|MST|HST|CST6CDT|EST5EDT'
    r'|MST7MDT|PST8PDT|NZ|GB|Eire|Iceland|Israel|Japan|Cuba|Egypt|Hongkong'
    r'|Iran|Jamaica|Kwajalein|Libya|Navajo|Poland|Portugal|PRC|ROC|ROK'
    r'|Singapore|Turkey|W-SU|Universal|Greenwich)',
    # EU and French VAT exemption reason codes, verbatim from the standard.
    r'^VATEX-',
    # Paper formats carry their own dimensions: "A4  0   210 x 297 mm".
    r'[\d.]+ x [\d.]+ mm',
    # Day-count conventions: 30E/360, A/365F, A/A ISDA.
    r'^\d*[A-Z]?/\d+[A-Z]?( (ISDA|AFB))?$',
    r'^A/A( (ISDA|AFB))?$',
    # PEPPOL party-identifier schemes: "Belgian VAT", "Swiss VAT".
    r'^[A-Z][A-Za-z ]* VAT$',
    # Technical model and field-type names used as selection values.
    r'^(ir|res|mail|stock|account|product)\.[a-z_.]+$',
    r'^[a-z][a-z0-9_]*$',
    r'^[a-z][a-z0-9_]*\.[a-z0-9_]+$',
)

# Named identifiers: schemes, standards, formats, institutions and products.
# Each is somebody's registered name, so it is written as that name.
SKIP |= {
    # e-invoicing profiles and party-identifier schemes
    'AS2 exchange', 'Australia (BIS Billing 3.0 A-NZ)', 'Australia ABN',
    'Austria UID', 'Austria VOKZ', 'Belgian Company Registry',
    'Business Registers Network', 'CLABE', 'Codice Fiscale',
    'Codice Univoco Unit\u00e0 Organizzativa iPA', 'DUNS Number',
    'Denmark CVR', 'Denmark P', 'Denmark SE',
    'Directorates of the European Commission', 'EAN Location Code',
    'EU Standard (Peppol Bis 3.0)', 'Estonia Company code',
    'European (RF83INV202400001)', 'Finland LY-tunnus', 'Finland OVT code',
    'France (FacturX)', 'France FRCTC Electronic Address',
    'France Register of legal persons', 'France SIRENE', 'France SIRET',
    'German Electronic Business Address', 'Germany (XRechnung)',
    'Germany Leitweg-ID', 'GS1 identification keys', 'Iceland Kennitala',
    'Indirizzo di Posta Elettronica Certificata', 'Italia FTI',
    'Italia Partita IVA', 'Japan IIN', 'Japan SST',
    'Kennziffer des Unternehmensregisters',
    'Latvia Unified registration number', 'Lithuania JAK',
    'Netherlands (NLCIUS)', 'Netherlands KvK', 'Netherlands OIN',
    'Nigeria Tax Identification', 'Norway Org.nr.',
    'O.F.T.P. (ODETTE File Transfer Protocol)',
    'SECETI Object Identifiers', 'SIA Object Identifiers',
    'SK Tax identification number (DI\u010c)', 'S.W.I.F.T',
    'Singapore (BIS Billing 3.0 SG)', 'Singapore UEN', 'Sweden Org.nr.',
    'Swiss UIDB', 'UBL.BE party identifier', 'USA EIN',
    # barcode and index types
    'B-tree', 'B-tree, excluding nulls', 'Barcode 1D', 'EAN-13', 'EAN-8',
    'GS1-128', 'Trigram', 'UPC-A',
    # products, services and fonts
    'Dymo', 'Gmail', 'Mercado Pago', 'Outlook', 'PayPal', 'Razorpay',
    'Stripe', 'Whatsapp', 'xe.com', 'Lato', 'Noto Sans Mono', 'Open Sans',
    'Oswald', 'Raleway', 'Roboto', 'Tajawal', 'Trapez',
    # Odoo's own easter egg, in French, about a pancake flying to Toronto.
    'La r\u00e9ponse D',
    "Qu'est-ce qu'il fout ce maudit pancake, tabernacle ?",
    "Qu'il n'est pas arriv\u00e9 \u00e0 Toronto",
    "Qu'il \u00e9tait suppos\u00e9 arriver \u00e0 Toronto",
    # shift patterns and units written as figures
    '2 x 7', '4 x 12', '4 x 7', 'kW',
}


def skips(term):
    """True when the term is an identifier, not words a person reads.

    An explicit translation always wins over a pattern. `^[A-Z][A-Za-z ]* VAT$`
    is meant for the PEPPOL schemes ("Belgian VAT") and it also matches the
    real field label "Not Subject to VAT", so the dicts are consulted first:
    a term somebody has deliberately translated is not an identifier.

    A term lifted out of a view carries that view's XML indentation, so a
    Python snippet shown as help text arrives with runs of spaces inside it.
    `SKIP` is written in the collapsed form and the test tries both.
    """
    if term in SKIP or ' '.join(term.split()) in SKIP:
        return True
    if term in ACTIONS or term in MODELS or term in FIELDS:
        return False
    if term in SELECTION or term in SERVER_ACTIONS or term in REPORTS:
        return False
    return any(_re.search(pattern, term) for pattern in SKIP_PATTERNS)

# Uppercase technology and standard names the lowercase pattern misses.
SKIP |= {
    'HTML', 'MCP', 'PDF', 'PDF (Wkhtmltopdf)', 'QR Code', 'QWeb', 'RPC',
    'ZPL', 'Writer', 'Legal Entity Identifier (LEI)',
}


# ---------------------------------------------------------------------------
# Selection values, server actions and report titles.
#
# A selection value is what a person picks in a dropdown, so it
# is the most visible layer of all - and the one most mixed up
# with identifiers, which `skips()` filters out by shape.
# ---------------------------------------------------------------------------

SELECTION = {
    "Advanced Edit": "تحرير متقدم",
    "All Activities": "كل الأنشطة",
    "All the events": "كل الأحداث",
    "Always Present": "حاضر دائمًا",
    "Always in rotation": "في التناوب دائمًا",
    "Assistant": "المساعد",
    "At Home": "في المنزل",
    "At Office": "في المكتب",
    "At Other": "في مكان آخر",
    "At Sales price": "بسعر البيع",
    "Billed not received": "مفوتر غير مستلم",
    "Boolean": "منطقي",
    "Bubble": "فقاعي",
    "By Days": "حسب الأيام",
    "By Duration": "حسب المدة",
    "By Full Months": "حسب الأشهر الكاملة",
    "By HR Responsible": "حسب مسؤول الموارد البشرية",
    "By HR Responsible and Time Off Approver":
        "حسب مسؤول الموارد البشرية ومعتمد الإجازات",
    "By Months": "حسب الأشهر",
    "By Rate": "حسب المعدل",
    "By Time Off Approver": "حسب معتمد الإجازات",
    "CNG": "غاز طبيعي مضغوط",
    "Calendar Days": "أيام تقويمية",
    "Calendar Members Only": "أعضاء التقويم فقط",
    "Capped Wage": "الأجر بعد السقف",
    "Compact": "مُدمج",
    "Computed in current payslip": "يُحسب في قسيمة الراتب الحالية",
    "Contract End": "نهاية العقد",
    "Contract Start": "بداية العقد",
    "Convert & Merge with Opportunities": "التحويل والدمج مع الفرص",
    "Create, Delete": "إنشاء، حذف",
    "Create, Read": "إنشاء، قراءة",
    "Create, Read, Delete": "إنشاء، قراءة، حذف",
    "Create, Read, Update": "إنشاء، قراءة، تعديل",
    "Create, Read, Update, Delete": "إنشاء، قراءة، تعديل، حذف",
    "Create, Update": "إنشاء، تعديل",
    "Create, Update, Delete": "إنشاء، تعديل، حذف",
    "Custom Demand": "طلب مخصص",
    "Custom Hours": "ساعات مخصصة",
    "Database non active": "قاعدة البيانات غير نشطة",
    "Dirty": "يحتاج إعادة حساب",
    "Done transcribing": "انتهى التحويل إلى نص",
    "Dynamic User": "مستخدم ديناميكي",
    "Electronic mail": "بريد إلكتروني",
    "Employee (Through a Payslip)": "الموظف (عبر قسيمة راتب)",
    "Employee (Through a Purchase Receipt)": "الموظف (عبر إيصال شراء)",
    "End of the Month": "نهاية الشهر",
    "End of the Quarter": "نهاية الربع",
    "End of the Year": "نهاية السنة",
    "Error, could not transcribe": "خطأ، تعذّر التحويل إلى نص",
    "Exceed": "تجاوز",
    "Expiring Contract": "عقد قارب على الانتهاء",
    "Expiring Work Permit": "إذن عمل قارب على الانتهاء",
    "File Transfer Protocol": "بروتوكول نقل الملفات",
    "From Quotation": "من عرض السعر",
    "Full Wage": "الأجر الكامل",
    "Generate images inside the media manager": "توليد الصور داخل مدير الوسائط",
    "Group Chat": "محادثة جماعية",
    "If Result is not zero": "إذا كانت النتيجة غير صفرية",
    "In amount": "بالمبلغ",
    "In percentage": "بالنسبة المئوية",
    "In rotation, with a limit": "في التناوب، بحد أقصى",
    "Indian Grouping": "التجميع الهندي",
    "Input Value": "القيمة المدخلة",
    "Invisible": "مخفي",
    "Invoiced not delivered": "مفوتر غير مسلّم",
    "Invoices to be issued": "فواتير بانتظار الإصدار",
    "Less than": "أقل من",
    "Lost (Reset)": "خسارة (إعادة تعيين)",
    "Manual Only": "يدوي فقط",
    "Matching rule": "قاعدة المطابقة",
    "Message Post Source": "مصدر نشر الرسالة",
    "Messaging": "المراسلة",
    "Newest first": "الأحدث أولًا",
    "Next Payslip": "قسيمة الراتب التالية",
    "No depreciation": "بلا إهلاك",
    "Non Technical": "غير تقني",
    "None (Paid by Company)": "لا شيء (تدفعه الشركة)",
    "Not Applicable": "غير منطبق",
    "Occurrences": "التكرارات",
    "Oldest first": "الأقدم أولًا",
    "On Order Confirmation": "عند تأكيد الأمر",
    "On a periodic basis": "على أساس دوري",
    "On invoice validation": "عند تصديق الفاتورة",
    "Out of rotation": "خارج التناوب",
    "Own Activities": "أنشطتي",
    "PDF generation error": "خطأ في توليد PDF",
    "Payroll Start Date": "تاريخ بداية الرواتب",
    "Payslip to be corrected": "قسيمة راتب بانتظار التصحيح",
    "Percentage of transaction": "نسبة من الحركة",
    "Periodic (at closing)": "دوري (عند الإغلاق)",
    "Perpetual (at invoicing)": "مستمر (عند الفوترة)",
    "Read, Delete": "قراءة، حذف",
    "Read, Update": "قراءة، تعديل",
    "Read, Update, Delete": "قراءة، تعديل، حذف",
    "Reference Schedule": "الجدول المرجعي",
    "Reminder Responsible": "مسؤول التذكير",
    "Restriction": "تقييد",
    "Reviewed, Submitted": "مُراجع، مُقدَّم",
    "Reviewed, Submitted, Paid": "مُراجع، مُقدَّم، مدفوع",
    "Semi-Automatic": "نصف تلقائي",
    "Shared Calendar Members Only": "أعضاء التقويم المشترك فقط",
    "Specific": "محدد",
    "Specific Role": "دور محدد",
    "Subcontracting RFQ": "طلب عرض سعر للتعاقد من الباطن",
    "Team members and invited portal users":
        "أعضاء الفريق ومستخدمو البوابة المدعوون",
    "Team members only": "أعضاء الفريق فقط",
    "To compute in next payslip": "يُحسب في قسيمة الراتب التالية",
    "Update, Delete": "تعديل، حذف",
    "Waiting for Answer": "بانتظار الإجابة",
    "Waiting for Child Session": "بانتظار الجلسة الفرعية",
    "Waiting for Client Result": "بانتظار نتيجة العميل",
    "Waiting for Confirmation": "بانتظار التأكيد",
    "Waiting for External Result": "بانتظار نتيجة خارجية",
    "Waiting for Model": "بانتظار النموذج",
    "When reaching this stage": "عند الوصول إلى هذه المرحلة",
    "X.400 address for mail text": "عنوان X.400 لنص البريد",
    "Z - Zero rated goods": "Z - سلع بنسبة صفر",
    "[BG] Bulgaria National Bank": "[BG] البنك الوطني البلغاري",
    "[BH] Central Bank of Bahrain": "[BH] مصرف البحرين المركزي",
    "[BR] Central Bank of Brazil": "[BR] البنك المركزي البرازيلي",
    "[CA] Bank of Canada": "[CA] بنك كندا",
    "[CH] Federal Tax Administration of Switzerland":
        "[CH] الإدارة الضريبية الفيدرالية السويسرية",
    "[CL] Central Bank of Chile via mindicador.cl":
        "[CL] البنك المركزي التشيلي عبر mindicador.cl",
    "[CO] Bank of the Republic": "[CO] بنك الجمهورية",
    "[CZ] Czech National Bank": "[CZ] البنك الوطني التشيكي",
    "[GT] Bank of Guatemala": "[GT] بنك غواتيمالا",
    "[HU] Magyar Nemzeti Bank": "[HU] البنك الوطني المجري",
    "[ID] Bank Indonesia": "[ID] بنك إندونيسيا",
    "[IT] Bank of Italy": "[IT] بنك إيطاليا",
    "[MX] Bank of Mexico": "[MX] بنك المكسيك",
    "[MY] Bank Negara Malaysia": "[MY] البنك المركزي الماليزي",
    "[PE] SUNAT (replaces Bank of Peru)": "[PE] هيئة SUNAT (بدلًا من بنك بيرو)",
    "[PL] National Bank of Poland": "[PL] البنك الوطني البولندي",
    "[RO] National Bank of Romania": "[RO] البنك الوطني الروماني",
    "[RS] National Bank of Serbia": "[RS] البنك الوطني الصربي",
    "[SA] Saudi Central Bank (SAMA)": "[SA] البنك المركزي السعودي (ساما)",
    "[SE] Sveriges Riksbank": "[SE] البنك المركزي السويدي",
    "[SI] Bank of Slovenia": "[SI] بنك سلوفينيا",
    "[TH] Bank of Thailand": "[TH] بنك تايلاند",
    "[TR] Central Bank of the Republic of Türkiye":
        "[TR] البنك المركزي لجمهورية تركيا",
    "[UK] HM Revenue & Customs": "[UK] هيئة الإيرادات والجمارك البريطانية",
    "[UY] Uruguayan Central Bank": "[UY] البنك المركزي الأوروغوايي",
    "a new batch transfer": "تحويل مجمّع جديد",
    "an existing batch transfer": "تحويل مجمّع قائم",
    "per day": "في اليوم",
    "the daily schedule": "الجدول اليومي",
    "the weekly schedule": "الجدول الأسبوعي",
}

SERVER_ACTIONS = {
    "(Un)Group lines by tax": "تجميع البنود حسب الضريبة أو إلغاء التجميع",
    "AI Embedding: Create records embedding":
        "التضمين الذكي: إنشاء تضمين السجلات",
    "AI Embedding: Update deprecated embedding models":
        "التضمين الذكي: تحديث نماذج التضمين المهجورة",
    "AI Tool: Continue Session": "أداة ذكية: متابعة الجلسة",
    "AI Tool: Create Audit Working File": "أداة ذكية: إنشاء ملف عمل التدقيق",
    "AI Tool: Create Livechat Lead":
        "أداة ذكية: إنشاء عميل محتمل من المحادثة المباشرة",
    "AI Tool: Describe Accounting Report": "أداة ذكية: وصف التقرير المحاسبي",
    "AI Tool: Expand Accounting Report Line":
        "أداة ذكية: توسيع بند التقرير المحاسبي",
    "AI Tool: Get Accounting Report Values":
        "أداة ذكية: قراءة قيم التقرير المحاسبي",
    "AI Tool: Get Audit Check Action Detail":
        "أداة ذكية: تفاصيل إجراء فحص التدقيق",
    "AI Tool: Get Livechat Lead creation parameters":
        "أداة ذكية: معايير إنشاء عميل محتمل من المحادثة المباشرة",
    "AI Tool: List Accounting Reports": "أداة ذكية: سرد التقارير المحاسبية",
    "AI Tool: MCP Retrieve initial context":
        "أداة ذكية: جلب السياق الابتدائي عبر MCP",
    "AI Tool: Open Accounting Report": "أداة ذكية: فتح التقرير المحاسبي",
    "AI Tool: Read Audit Checks": "أداة ذكية: قراءة فحوص التدقيق",
    "AI Tool: Read Binary Content": "أداة ذكية: قراءة المحتوى الثنائي",
    "AI Tool: Save Audit Cycle Findings": "أداة ذكية: حفظ ملاحظات دورة التدقيق",
    "AI Tool: Select Accounting Report Identity":
        "أداة ذكية: اختيار هوية التقرير المحاسبي",
    "AI Tool: Set Working Audit File": "أداة ذكية: تعيين ملف التدقيق الجاري",
    "AI Tool: Start Session": "أداة ذكية: بدء الجلسة",
    "AI Web Scraper: Run Batches": "مستخرج الويب الذكي: تشغيل الدفعات",
    "AI: Ask User Question": "الذكاء الاصطناعي: سؤال المستخدم",
    "Account: Inventory Valuation Closing": "المحاسبة: إغلاق تقييم المخزون",
    "Add Payslip Adjustments": "إضافة تسويات قسيمة الراتب",
    "Add a Payment Method": "إضافة طريقة دفع",
    "Audit Custom Target": "هدف تدقيق مخصص",
    "Company Form": "نموذج الشركة",
    "Create Payslip Adjustment": "إنشاء تسوية قسيمة راتب",
    "Discuss: sync channel last interest":
        "المحادثات: مزامنة آخر اهتمام بالقناة",
    "Download Attachments": "تنزيل المرفقات",
    "Edit in Spreadsheet": "التحرير في الجدول الحسابي",
    "End of Collaboration": "نهاية التعاون",
    "Explain Analyze": "شرح خطة التنفيذ",
    "Generate Meal Vouchers Report": "توليد تقرير بدل الوجبات",
    "Generate PDF": "توليد PDF",
    "HR: Apply employee departures": "الموارد البشرية: تطبيق مغادرات الموظفين",
    "Location Barcode (PDF)": "باركود الموقع (PDF)",
    "Location Barcode (ZPL)": "باركود الموقع (ZPL)",
    "Mail: End polls": "البريد: إنهاء الاستطلاعات",
    "Mark as Confirmed": "تعليم كمؤكد",
    "Payment: Run Post-processing": "الدفع: تشغيل المعالجة اللاحقة",
    "Payment: Run Processing": "الدفع: تشغيل المعالجة",
    "Payroll: Generate payrun for employee types with auto post":
        "الرواتب: توليد دورة الرواتب لأنواع الموظفين ذوي النشر التلقائي",
    "Payroll: Warning Email Alert": "الرواتب: تنبيه بالبريد",
    "Process Automatic Reminders": "معالجة التذكيرات التلقائية",
    "Resource: Clean up calendar attendances": "الموارد: تنظيف حضور التقويم",
    "Skills: Add an activity to employees with missing or expiring certifications":
        "المهارات: إضافة نشاط للموظفين الذين تنقصهم شهادات أو قاربت على الانتهاء",
    "Start Pay Run": "بدء دورة الرواتب",
    "Time Off: Generate Public Holidays": "الإجازات: توليد العطل الرسمية",
    "Time Off: Process daily time rules": "الإجازات: معالجة قواعد الوقت اليومية",
    "Time Off: Process weekly time rules":
        "الإجازات: معالجة قواعد الوقت الأسبوعية",
    "Time off Analysis by Employee and Time Type":
        "تحليل الإجازات حسب الموظف ونوع الوقت",
    "Try to reconcile automatically your transactions":
        "محاولة تسوية حركاتك تلقائيًا",
    "Unmatch": "إلغاء المطابقة",
}

REPORTS = {
    "Print Reminder Letter": "طباعة خطاب التذكير",
    "Product Labels (Dymo)": "ملصقات المنتجات (Dymo)",
    "Product Labels (PDF)": "ملصقات المنتجات (PDF)",
}

# Found on the second pass, once selection values were being written.
SELECTION.update({
    "CSV File": "ملف CSV",
    "EAN-13 to UPC-A": "من EAN-13 إلى UPC-A",
    "UPC-A to EAN-13": "من UPC-A إلى EAN-13",
    "Gmail OAuth Authentication": "مصادقة Gmail عبر OAuth",
    "Outlook OAuth Authentication": "مصادقة Outlook عبر OAuth",
    "IMAP Server": "خادم IMAP",
    "TLS (STARTTLS), encryption only": "TLS (STARTTLS)، تشفير فقط",
})
SERVER_ACTIONS["Download (vCard)"] = "تنزيل (vCard)"

# A software licence name and an e-invoicing profile: both are names.
SKIP |= {'Affero GPL-3', 'Germany (ZUGFeRD)'}

# Manufacturing again: present only on the aluminium and kitchens companies.
SELECTION.update({
    "Summarize timesheet suggestions": "تلخيص اقتراحات الجدول الزمني",
    "Theoretical time": "الوقت النظري",
})
SERVER_ACTIONS.update({
    "Compare BoMs": "مقارنة قوائم المواد",
    "Plan at Date": "التخطيط بتاريخ",
    "Work Orders Planning Kanban": "كانبان تخطيط أوامر العمل",
})


# Shapes that turn up only inside view architecture. A view's translatable
# terms are whatever sits between its tags, and that includes fragments of
# CSS and HTML that were split across an inline attribute, placeholder
# examples (a sample invoice number, a demo person), bare amounts, and
# QWeb or Python expressions. None of them is text a person reads as words.
VIEW_SKIP_PATTERNS = (
    r'!important',                      # a style declaration, cut in half
    r'^&(amp|lt|gt|nbsp);',             # escaped markup, not words
    r'&(lt|gt);(/?)(td|th|tr|table|div|span|br)\b',
    r'^[\s&a-z;]*$',                    # whitespace and entities only
    r'^\W*$',                           # punctuation only
    r'^[A-Z]{2}\d[\dA-Z]{6,}$',          # an IBAN or similar reference
    r'^[A-Z]{2,}[/_-]?\d[\d/_-]*$',      # INV001, BO00004, VINT_1000
    r'^\d[\d.,]*\s*(USD|EUR|KWD|GBP|%)?$',   # a bare figure or amount
    r'^[\d.,]+ (USD|EUR|KWD|GBP)$',
    r'^\d+-[A-Z]+-\d+$',                # 1-ABC-123
    r'^WH/',                            # the demo warehouse's own codes
    r'%[sdr]\b|%\(|\{\{|#\{|\bobject\.|\braw_value\b',  # expressions
    r'^\^|\d|\[\d|\(\[',             # ZPL commands and regexes
    r'^Authorization:|^/[a-z]+$',       # a header name, a URL path
    r'^\d{3}: ',                        # "422: Unprocessable Entity"
)


def view_skips(term):
    """True when a view term is markup, a placeholder value or code."""
    term = (term or '').strip()
    if not term:
        return True
    if skips(term):
        return True
    return any(_re.search(p, term) for p in VIEW_SKIP_PATTERNS)


VIEW_TERMS = {}
VIEW_TERMS['"Automatic Invoice Reminders" is currently disabled.'] = 'ميزة «تذكيرات الفواتير التلقائية» معطّلة حاليًا.'
VIEW_TERMS['# Records'] = 'عدد السجلات'
VIEW_TERMS['% On Time'] = '% في الوقت المحدد'
VIEW_TERMS['- deadline:'] = '- الموعد النهائي:'
VIEW_TERMS[': the'] = ': الـ'
VIEW_TERMS['A new expense is waiting for your approval in Odoo.'] = 'هناك نفقة جديدة بانتظار اعتمادك في أودو.'
VIEW_TERMS['A note'] = 'ملاحظة'
VIEW_TERMS['A restriction is an access rights without group that is globally applied                                             and that cannot be bypassed. A permission is an access right associated with a group                                             that is constrained by their domain and the restrictions'] = 'التقييد صلاحية بلا مجموعة تُطبّق عمومًا ولا يمكن تجاوزها. أما الإذن فصلاحية مرتبطة بمجموعة، محدودة بنطاقها وبالتقييدات'
VIEW_TERMS['A supporting document is required for this type of time type.'] = 'هذا النوع من الوقت يتطلب مستندًا مؤيدًا.'
VIEW_TERMS['Access Right'] = 'صلاحية الوصول'
VIEW_TERMS['Access name...'] = 'اسم الصلاحية...'
VIEW_TERMS['Account Details'] = 'تفاصيل الحساب'
VIEW_TERMS['Account Loan Line'] = 'بند حساب القرض'
VIEW_TERMS['Accounting import'] = 'استيراد محاسبي'
VIEW_TERMS['Accounts used by the inventory valuation report to accrue the value of goods delivered but not invoiced yet, or invoiced but not delivered yet.'] = 'الحسابات التي يستخدمها تقرير تقييم المخزون لاستحقاق قيمة السلع المسلّمة غير المفوترة، أو المفوترة غير المسلّمة.'
VIEW_TERMS['Accounts used by the inventory valuation report to accrue the value of goods received but not billed yet, or billed but not received yet.'] = 'الحسابات التي يستخدمها تقرير تقييم المخزون لاستحقاق قيمة السلع المستلمة غير المفوترة، أو المفوترة غير المستلمة.'
VIEW_TERMS['Action Required'] = 'إجراء مطلوب'
VIEW_TERMS['Active Asset'] = 'أصل نشط'
VIEW_TERMS['Add Adjustment'] = 'إضافة تسوية'
VIEW_TERMS['Add Cc recipients...'] = 'إضافة مستلمي نسخة...'
VIEW_TERMS['Add Employees'] = 'إضافة موظفين'
VIEW_TERMS['Add Inputs'] = 'إضافة مدخلات'
VIEW_TERMS['Add Line'] = 'إضافة بند'
VIEW_TERMS['Add Members'] = 'إضافة أعضاء'
VIEW_TERMS['Add Note'] = 'إضافة ملاحظة'
VIEW_TERMS['Add Public Holidays'] = 'إضافة عطل رسمية'
VIEW_TERMS['Add a QR-code to your invoices so that your customers can pay instantly with their banking application.'] = 'أضف رمز QR إلى فواتيرك ليدفع عملاؤك فورًا من تطبيق بنكهم.'
VIEW_TERMS['Add a move line'] = 'إضافة بند حركة'
VIEW_TERMS['Add a note on the printed payslip.'] = 'إضافة ملاحظة على قسيمة الراتب المطبوعة.'
VIEW_TERMS['Add a transfer'] = 'إضافة تحويل'
VIEW_TERMS['Add an adjustment'] = 'إضافة تسوية'
VIEW_TERMS['Add attendees...'] = 'إضافة حاضرين...'
VIEW_TERMS['Add note'] = 'إضافة ملاحظة'
VIEW_TERMS['Add pickings to'] = 'إضافة الأذون إلى'
VIEW_TERMS['Add product'] = 'إضافة منتج'
VIEW_TERMS['Add section'] = 'إضافة قسم'
VIEW_TERMS['Add to Batch'] = 'إضافة إلى دفعة'
VIEW_TERMS["Add to the 'Print' menu"] = 'إضافة إلى قائمة «طباعة»'
VIEW_TERMS['Additional info that will be printed below the rule'] = 'معلومات إضافية تُطبع أسفل القاعدة'
VIEW_TERMS['Additional information'] = 'معلومات إضافية'
VIEW_TERMS['Advanced Edit: create and update tasks, change their priority, and move them between stages.'] = 'التحرير المتقدم: إنشاء المهام وتعديلها، وتغيير أولويتها، ونقلها بين المراحل.'
VIEW_TERMS['After a year, unused accrued time will be :'] = 'بعد سنة، يكون الوقت المستحق غير المستخدم:'
VIEW_TERMS['All Currencies'] = 'كل العملات'
VIEW_TERMS['All Maintenance Teams'] = 'كل فرق الصيانة'
VIEW_TERMS['All Pricelists'] = 'كل قوائم الأسعار'
VIEW_TERMS['All employee types'] = 'كل أنواع الموظفين'
VIEW_TERMS['Allow Dynamic Client Registration (DCR)'] = 'السماح بتسجيل العميل الديناميكي (DCR)'
VIEW_TERMS['Allow users to return products'] = 'السماح للمستخدمين بإرجاع المنتجات'
VIEW_TERMS['Alternative Purchase Order'] = 'أمر شراء بديل'
VIEW_TERMS['Alternative Warning'] = 'تنبيه البديل'
VIEW_TERMS['Alternatives'] = 'البدائل'
VIEW_TERMS['Amount of'] = 'مبلغ'
VIEW_TERMS['An'] = 'الـ'
VIEW_TERMS['Annual Inventory Date'] = 'تاريخ الجرد السنوي'
VIEW_TERMS['Annual Leave Time-off Type'] = 'نوع الإجازة السنوية'
VIEW_TERMS['Anomalies'] = 'الحالات الشاذة'
VIEW_TERMS['Anonymize Journal Entries'] = 'إخفاء هوية قيود اليومية'
VIEW_TERMS['Apply rounding to the total amount of a sales invoice.'] = 'تطبيق التقريب على إجمالي فاتورة البيع.'
VIEW_TERMS['Archive or Delete Event'] = 'أرشفة الحدث أو حذفه'
VIEW_TERMS['Archive or Delete Events'] = 'أرشفة الأحداث أو حذفها'
VIEW_TERMS['Are you sure you want to delete this location?'] = 'هل تريد بالتأكيد حذف هذا الموقع؟'
VIEW_TERMS['Are you sure you want to delete this recurring location?'] = 'هل تريد بالتأكيد حذف هذا الموقع المتكرر؟'
VIEW_TERMS['Are you sure you want to proceed this transfer with moves that have no demand?'] = 'هل تريد بالتأكيد متابعة هذا التحويل بحركات بلا طلب؟'
VIEW_TERMS["Are you sure you want to void the authorized transaction? This                                  action can't be undone."] = 'هل تريد بالتأكيد إلغاء الحركة المخوّلة؟ لا يمكن التراجع عن هذا الإجراء.'
VIEW_TERMS['Arrival Confirmation'] = 'تأكيد الوصول'
VIEW_TERMS['Assign to Me'] = 'تعيينه لي'
VIEW_TERMS['Assistant Rule'] = 'قاعدة المساعد'
VIEW_TERMS['Attendees will be notified upon confirmation.'] = 'سيُبلّغ الحاضرون عند التأكيد.'
VIEW_TERMS['Audit Checks List'] = 'قائمة فحوص التدقيق'
VIEW_TERMS['Automatically track your device activity and turn it into timesheets. Your data remains private.'] = 'تتبّع نشاط جهازك تلقائيًا وحوّله إلى جداول زمنية. تبقى بياناتك خاصة.'
VIEW_TERMS['Bank Information'] = 'المعلومات البنكية'
VIEW_TERMS['Barcode Lookup'] = 'البحث بالباركود'
VIEW_TERMS['Barcodes can be configured on'] = 'يمكن تهيئة الباركود على'
VIEW_TERMS['Base Currency'] = 'العملة الأساسية'
VIEW_TERMS['Base/Unit'] = 'الأساس/الوحدة'
VIEW_TERMS['Based on average daily demands from'] = 'بناءً على متوسط الطلب اليومي من'
VIEW_TERMS['Batch Name'] = 'اسم الدفعة'
VIEW_TERMS['Batch Transfers not finished'] = 'تحويلات مجمّعة غير منتهية'
VIEW_TERMS['Bill Qty'] = 'الكمية المفوترة'
VIEW_TERMS['Billing addresses'] = 'عناوين الفوترة'
VIEW_TERMS['Bills to Receive'] = 'فواتير منتظرة'
VIEW_TERMS['Buy Credits'] = 'شراء أرصدة'
VIEW_TERMS['By default, next physical inventory will be scheduled at this date'] = 'افتراضيًا، يُجدول الجرد الفعلي القادم في هذا التاريخ'
VIEW_TERMS['CSV, XLS and XLSX files cannot be imported automatically.'] = 'لا يمكن استيراد ملفات CSV وXLS وXLSX تلقائيًا.'
VIEW_TERMS['Calendar name'] = 'اسم التقويم'
VIEW_TERMS['Can Be Requested'] = 'قابل للطلب'
VIEW_TERMS['Cancel Alternatives'] = 'إلغاء البدائل'
VIEW_TERMS['Cancel Assets'] = 'إلغاء الأصول'
VIEW_TERMS['Cancel End of Collaboration'] = 'إلغاء نهاية التعاون'
VIEW_TERMS['Cap Reimbursement to Policy'] = 'تحديد سقف الاسترداد حسب السياسة'
VIEW_TERMS['Chatter of the record'] = 'سجل محادثات السجل'
VIEW_TERMS['Check your inbox! We sent a code to'] = 'تحقّق من بريدك! أرسلنا رمزًا إلى'
VIEW_TERMS['Choose'] = 'اختر'
VIEW_TERMS['Choose a Time Off Type'] = 'اختر نوع الإجازة'
VIEW_TERMS['Choose a company closing date for your monthly payruns.'] = 'اختر تاريخ إغلاق الشركة لدورات الرواتب الشهرية.'
VIEW_TERMS['Choose a role...'] = 'اختر دورًا...'
VIEW_TERMS['Choose a salary rule'] = 'اختر قاعدة راتب'
VIEW_TERMS['Choose followers...'] = 'اختر متابعين...'
VIEW_TERMS['Choose the appropriate access level for your collaborators:'] = 'اختر مستوى الوصول المناسب لمتعاونيك:'
VIEW_TERMS['Choose the date when you plan to start using Odoo for your Payroll.'] = 'اختر التاريخ الذي تنوي فيه بدء استخدام أودو للرواتب.'
VIEW_TERMS['Choose whether to correct this payslip, only revert it or keep it as it is'] = 'اختر تصحيح قسيمة الراتب هذه، أو عكسها فقط، أو إبقاءها كما هي'
VIEW_TERMS['City...'] = 'المدينة...'
VIEW_TERMS['Clear Selected'] = 'إلغاء تحديد المحدد'
VIEW_TERMS['Code used in salary rules'] = 'الرمز المستخدم في قواعد الراتب'
VIEW_TERMS['Code used in work entry exports'] = 'الرمز المستخدم في تصدير قيود العمل'
VIEW_TERMS['Comma-separated ids of Cc recipient partners'] = 'معرّفات شركاء نسخة البريد، مفصولة بفواصل'
VIEW_TERMS['Comma-separated ids of To recipient partners'] = 'معرّفات شركاء المستلمين، مفصولة بفواصل'
VIEW_TERMS['Communication History'] = 'سجل المراسلات'
VIEW_TERMS['Company Employer'] = 'الشركة صاحبة العمل'
VIEW_TERMS['Company Total'] = 'إجمالي الشركة'
VIEW_TERMS['Company default schedule'] = 'جدول الشركة الافتراضي'
VIEW_TERMS['Compare Product Lines'] = 'مقارنة بنود المنتجات'
VIEW_TERMS['Comparison:'] = 'المقارنة:'
VIEW_TERMS['Configure Later'] = 'التهيئة لاحقًا'
VIEW_TERMS['Configure your tax returns'] = 'تهيئة إقراراتك الضريبية'
VIEW_TERMS['Confirm access'] = 'تأكيد الوصول'
VIEW_TERMS['Contract Period'] = 'مدة العقد'
VIEW_TERMS['Copy plan'] = 'نسخ الخطة'
VIEW_TERMS['Copy query'] = 'نسخ الاستعلام'
VIEW_TERMS['Copy query plan'] = 'نسخ خطة الاستعلام'
VIEW_TERMS['Correct related payslips'] = 'تصحيح قسائم الرواتب المرتبطة'
VIEW_TERMS['Count of allocations for this time type (approved or waiting for approbation) with a validity period starting this year.'] = 'عدد التخصيصات لهذا النوع من الوقت (المعتمدة أو بانتظار الاعتماد) التي تبدأ صلاحيتها هذه السنة.'
VIEW_TERMS['Count of time off requests for this time type (approved or waiting for approbation) with a start date in the current year.'] = 'عدد طلبات الإجازة لهذا النوع من الوقت (المعتمدة أو بانتظار الاعتماد) التي تبدأ في السنة الحالية.'
VIEW_TERMS['Create API Key'] = 'إنشاء مفتاح واجهة برمجة'
VIEW_TERMS['Create Employee Records'] = 'إنشاء سجلات موظفين'
VIEW_TERMS['Create Key'] = 'إنشاء مفتاح'
VIEW_TERMS['Create a call for tender by adding alternative requests for quotation to different vendors.                                 Make your choice by selecting the best combination of lead time, OTD and/or total amount.                                 By comparing product lines you can also decide to order some products from one vendor and others from another vendor.'] = 'أنشئ دعوة مناقصة بإضافة طلبات عروض سعر بديلة لمورّدين مختلفين. اختر أفضل مزيج من مدة التوريد والالتزام بموعد التسليم والمبلغ الإجمالي. وبمقارنة بنود المنتجات يمكنك أيضًا طلب بعض المنتجات من مورّد وأخرى من مورّد آخر.'
VIEW_TERMS['Current Company'] = 'الشركة الحالية'
VIEW_TERMS['Custom Call Servers'] = 'خوادم مكالمات مخصصة'
VIEW_TERMS['Custom SFU Bundle'] = 'حزمة SFU مخصصة'
VIEW_TERMS['Customized'] = 'مُخصّص'
VIEW_TERMS['Daily Rates'] = 'المعدلات اليومية'
VIEW_TERMS['Dashboard Filters'] = 'مرشحات لوحة البيانات'
VIEW_TERMS['Dashboard name'] = 'اسم لوحة البيانات'
VIEW_TERMS['Date if same'] = 'التاريخ إن كان نفسه'
VIEW_TERMS['Declining factor'] = 'معامل التناقص'
VIEW_TERMS['Default deadline for the activities'] = 'الموعد النهائي الافتراضي للأنشطة'
VIEW_TERMS['Default visibility'] = 'الظهور الافتراضي'
VIEW_TERMS['Default working hours used for this company'] = 'ساعات العمل الافتراضية لهذه الشركة'
VIEW_TERMS['Default: Attendance'] = 'الافتراضي: الحضور'
VIEW_TERMS['Deferred Time Off'] = 'إجازات مرحّلة'
VIEW_TERMS['Define a condition based on the quantity of work made by the employee on a specific period of time.'] = 'حدّد شرطًا بناءً على كمية العمل التي أنجزها الموظف في فترة زمنية معينة.'
VIEW_TERMS['Define when payslips are printed and sent to employees'] = 'حدّد موعد طباعة قسائم الرواتب وإرسالها للموظفين'
VIEW_TERMS['Defined in the general settings'] = 'محدد في الإعدادات العامة'
VIEW_TERMS['Defines if the report is used in the invoice wizard'] = 'يحدّد ما إذا كان التقرير يُستخدم في معالج الفواتير'
VIEW_TERMS['Defines the number of days the API keys will be alive for users in this group'] = 'يحدّد عدد الأيام التي تبقى فيها مفاتيح الواجهة صالحة لمستخدمي هذه المجموعة'
VIEW_TERMS['Delete homeworking location'] = 'حذف موقع العمل من المنزل'
VIEW_TERMS['Delivery addresses'] = 'عناوين التسليم'
VIEW_TERMS['Depreciation Model name'] = 'اسم نموذج الإهلاك'
VIEW_TERMS["Describe how to compute this field, or type '/' for commands..."] = 'اشرح كيف يُحسب هذا الحقل، أو اكتب «/» للأوامر...'
VIEW_TERMS['Describe your activity...'] = 'اوصف نشاطك...'
VIEW_TERMS['Disc %'] = 'الخصم %'
VIEW_TERMS['Display line numbers on Sales Orders.'] = 'عرض أرقام البنود على أوامر البيع.'
VIEW_TERMS['Display only non-storable goods lines'] = 'عرض بنود السلع غير المخزّنة فقط'
VIEW_TERMS['Display only storable goods lines'] = 'عرض بنود السلع المخزّنة فقط'
VIEW_TERMS['Display the total amount of an invoice in words'] = 'عرض إجمالي مبلغ الفاتورة كتابةً'
VIEW_TERMS['Display your partners on a dedicated website page.'] = 'اعرض شركاءك في صفحة مخصصة على الموقع.'
VIEW_TERMS['Do you want to correct this payslip or only revert it?'] = 'هل تريد تصحيح قسيمة الراتب هذه أم عكسها فقط؟'
VIEW_TERMS['Do you want to correct those payslips or only revert them?'] = 'هل تريد تصحيح قسائم الرواتب هذه أم عكسها فقط؟'
VIEW_TERMS["Doesn't impact net salary"] = 'لا يؤثر على الراتب الصافي'
VIEW_TERMS['Done, I have saved it'] = 'تم، حفظته'
VIEW_TERMS['Down payment:'] = 'الدفعة المقدمة:'
VIEW_TERMS['Draft Pay Runs'] = 'دورات رواتب مسودة'
VIEW_TERMS['Drag blocks here to add them above the error message'] = 'اسحب الكتل هنا لإضافتها فوق رسالة الخطأ'
VIEW_TERMS['Drag blocks here to add them below the error message'] = 'اسحب الكتل هنا لإضافتها أسفل رسالة الخطأ'
VIEW_TERMS['Duplicate & Edit for Current Employee'] = 'نسخ وتحرير للموظف الحالي'
VIEW_TERMS['Duplicate this access to customize it'] = 'انسخ هذه الصلاحية لتخصيصها'
VIEW_TERMS['EXPLAIN (ANALYZE, COSTS, VERBOSE, BUFFERS). This really runs the query: data changes are rolled back, but it takes the same locks and can be as slow as the original execution.'] = 'EXPLAIN (ANALYZE, COSTS, VERBOSE, BUFFERS). هذا ينفّذ الاستعلام فعليًا: تُلغى تغييرات البيانات، لكنه يأخذ الأقفال نفسها وقد يكون بطيئًا كالتنفيذ الأصلي.'
VIEW_TERMS['Edit Client Bundle'] = 'تحرير حزمة العميل'
VIEW_TERMS['Edit: can create and update tasks.'] = 'التحرير: يمكنه إنشاء المهام وتعديلها.'
VIEW_TERMS["Employee's Name (e.g. John Doe, ...)"] = 'اسم الموظف (مثال: محمد أحمد، ...)'
VIEW_TERMS['Enable the optimal routing features and the map style provided by Mapbox on the map view'] = 'تمكين ميزات التوجيه الأمثل ونمط الخريطة من Mapbox في عرض الخريطة'
VIEW_TERMS['Enable this option to merge journal entries when processing a payrun, so individual employee amount are not distinguishable in accounting. This also disables the pay button on individual payslips.'] = 'مكّن هذا الخيار لدمج قيود اليومية عند معالجة دورة الرواتب، فلا تُميّز مبالغ الموظفين فرديًا في المحاسبة. يعطّل هذا أيضًا زر الدفع على قسائم الرواتب الفردية.'
VIEW_TERMS['End of Contract'] = 'نهاية العقد'
VIEW_TERMS['Enter a Description'] = 'أدخل وصفًا'
VIEW_TERMS['Enter a Description...'] = 'أدخل وصفًا...'
VIEW_TERMS['Enter a description...'] = 'أدخل وصفًا...'
VIEW_TERMS['Enter code'] = 'أدخل الرمز'
VIEW_TERMS['Enter verification code'] = 'أدخل رمز التحقق'
VIEW_TERMS['Estimated Costs'] = 'التكاليف التقديرية'
VIEW_TERMS['Every payslip'] = 'كل قسيمة راتب'
VIEW_TERMS['Excl. Tax)'] = 'قبل الضريبة)'
VIEW_TERMS['Exclude Refused'] = 'استثناء المرفوض'
VIEW_TERMS['Expected delivery'] = 'التسليم المتوقع'
VIEW_TERMS['Expense Bills'] = 'فواتير النفقات'
VIEW_TERMS['Expenses to post'] = 'نفقات بانتظار النشر'
VIEW_TERMS['Expenses, Services & Materials'] = 'النفقات والخدمات والمواد'
VIEW_TERMS['Expires'] = 'ينتهي'
VIEW_TERMS['First Payrun Date'] = 'تاريخ أول دورة رواتب'
VIEW_TERMS['Fixed-term Contract'] = 'عقد محدد المدة'
VIEW_TERMS['For Perpetual Continental Only'] = 'للتقييم المستمر القاري فقط'
VIEW_TERMS['Gain for the year :'] = 'المكسب للسنة:'
VIEW_TERMS['General Source Location'] = 'موقع المصدر العام'
VIEW_TERMS['Generate Draft Journal Entries'] = 'توليد قيود يومية مسودة'
VIEW_TERMS['Generate salary adjustmensts for multiple employees'] = 'توليد تسويات رواتب لعدة موظفين'
VIEW_TERMS['Get the latitude and the longitude of your partners'] = 'احصل على خط عرض شركائك وخط طولهم'
VIEW_TERMS['Give Salary'] = 'منح راتب'
VIEW_TERMS['Give Time'] = 'منح وقت'
VIEW_TERMS['Give priority if'] = 'إعطاء الأولوية إذا'
VIEW_TERMS['Go to Quotation'] = 'الانتقال إلى عرض السعر'
VIEW_TERMS['Has Views'] = 'له عروض'
VIEW_TERMS['Hi'] = 'مرحبًا'
VIEW_TERMS['Holiday Rate'] = 'معدل العطلة'
VIEW_TERMS['Holiday Rate (%)'] = 'معدل العطلة (%)'
VIEW_TERMS['I want to order'] = 'أريد أن أطلب'
VIEW_TERMS['If set, only selected types will be considered by this rule.'] = 'إذا حُدّد، فلن تأخذ هذه القاعدة في الحسبان إلا الأنواع المحددة.'
VIEW_TERMS['If this checkbox is ticked, the default fiscal position that applies will                                            depend upon the output of the verification by the European VIES Service.'] = 'إذا فُعّل هذا الخيار، فسيتوقف الوضع الضريبي الافتراضي المطبّق على نتيجة التحقق من خدمة VIES الأوروبية.'
VIEW_TERMS['If you are not subject to VAT, you will have no sale taxes and only non deductible taxes activated'] = 'إذا لم تكن خاضعًا للقيمة المضافة، فلن تكون لديك ضرائب بيع، وتُفعّل الضرائب غير القابلة للخصم فقط'
VIEW_TERMS['Implied Group'] = 'المجموعة المستلزمة'
VIEW_TERMS['Implying Group'] = 'المجموعة المستلزِمة'
VIEW_TERMS['Import Attachments'] = 'استيراد المرفقات'
VIEW_TERMS['Import Expense Attachments'] = 'استيراد مرفقات النفقات'
VIEW_TERMS['Import Shopee orders and sync deliveries'] = 'استيراد أوامر Shopee ومزامنة التسليمات'
VIEW_TERMS['In Contract'] = 'في العقد'
VIEW_TERMS['In order to setup reminders, please provide the first pay period to be processed in Odoo, and the day you plan to close the payruns.'] = 'لتهيئة التذكيرات، حدّد أول فترة رواتب تُعالج في أودو، واليوم الذي تنوي فيه إغلاق دورات الرواتب.'
VIEW_TERMS['In-App Purchase Account'] = 'حساب الشراء داخل التطبيق'
VIEW_TERMS['In-App Purchase Service Packs'] = 'حزم خدمات الشراء داخل التطبيق'
VIEW_TERMS['Input Options'] = 'خيارات المدخلات'
VIEW_TERMS['Inputs'] = 'المدخلات'
VIEW_TERMS['Inputtable on'] = 'قابل للإدخال على'
VIEW_TERMS['Instructions for the user to fill in the input value of this salary rule on the payslip.'] = 'إرشادات للمستخدم لتعبئة القيمة المدخلة لقاعدة الراتب هذه في قسيمة الراتب.'
VIEW_TERMS['Invalid Statement'] = 'كشف حساب غير صالح'
VIEW_TERMS['Inventory Accounting'] = 'محاسبة المخزون'
VIEW_TERMS['Invite Portal Users'] = 'دعوة مستخدمي البوابة'
VIEW_TERMS['Invoice Report'] = 'تقرير الفاتورة'
VIEW_TERMS['Invoiced Qty'] = 'الكمية المفوترة'
VIEW_TERMS['Invoices from an expense, approved but not posted yet'] = 'فواتير من نفقة، معتمدة ولم تُنشر بعد'
VIEW_TERMS['Invoices to be Issued'] = 'فواتير بانتظار الإصدار'
VIEW_TERMS['Issued by Government'] = 'صادر من الحكومة'
VIEW_TERMS["It looks like the URL you are accessing doesn't support the format of the request."] = 'يبدو أن الرابط الذي تصل إليه لا يدعم صيغة الطلب.'
VIEW_TERMS['It looks like the request you made could not be processed due to semantic errors.'] = 'يبدو أن الطلب الذي أرسلته لم تتم معالجته بسبب أخطاء دلالية.'
VIEW_TERMS['Keep Alternatives'] = 'الإبقاء على البدائل'
VIEW_TERMS['Keep current team'] = 'الإبقاء على الفريق الحالي'
VIEW_TERMS['Keep current teams'] = 'الإبقاء على الفرق الحالية'
VIEW_TERMS['Keep current user'] = 'الإبقاء على المستخدم الحالي'
VIEW_TERMS['Keep current users'] = 'الإبقاء على المستخدمين الحاليين'
VIEW_TERMS['Keep empty for no email alerts'] = 'اتركه فارغًا لإلغاء تنبيهات البريد'
VIEW_TERMS['Keep lines'] = 'الإبقاء على البنود'
VIEW_TERMS['Keep track of what this access right does and why it exists...'] = 'سجّل ما تفعله هذه الصلاحية وسبب وجودها...'
VIEW_TERMS['Keep track of what this groups does and why it exists...'] = 'سجّل ما تفعله هذه المجموعة وسبب وجودها...'
VIEW_TERMS['Keep track of what this report action does and why it exists...'] = 'سجّل ما يفعله إجراء التقرير هذا وسبب وجوده...'
VIEW_TERMS['Keep track of what this scope does and why it exists...'] = 'سجّل ما يفعله هذا النطاق وسبب وجوده...'
VIEW_TERMS['Keep track of what this view does and why it exists'] = 'سجّل ما يفعله هذا العرض وسبب وجوده'
VIEW_TERMS['Key Name — your only way to identify that key'] = 'اسم المفتاح — وسيلتك الوحيدة للتعرّف عليه'
VIEW_TERMS['Kuwaiti Localization'] = 'التوطين الكويتي'
VIEW_TERMS['Leads/Opportunities to merge'] = 'العملاء المحتملون أو الفرص المطلوب دمجها'
VIEW_TERMS['Leave as it is'] = 'اتركه كما هو'
VIEW_TERMS['Ledger Journal'] = 'يومية الدفتر'
VIEW_TERMS['Lets any MCP client register itself and request tokens.'] = 'يتيح لأي عميل MCP تسجيل نفسه وطلب الرموز.'
VIEW_TERMS['Limits'] = 'الحدود'
VIEW_TERMS['Link RFQs together and compare them.'] = 'اربط طلبات عروض السعر ببعضها وقارنها.'
VIEW_TERMS['Link to Existing RfQ'] = 'الربط بطلب عرض سعر قائم'
VIEW_TERMS['Load Public Holidays'] = 'تحميل العطل الرسمية'
VIEW_TERMS['Location From Name'] = 'اسم موقع المصدر'
VIEW_TERMS['Location To Name'] = 'اسم موقع الوصول'
VIEW_TERMS['Log a note'] = 'تدوين ملاحظة'
VIEW_TERMS['Lot Number'] = 'رقم التشغيلة'
VIEW_TERMS['Lot/Serial Number:'] = 'رقم التشغيلة/الرقم التسلسلي:'
VIEW_TERMS['MCP OAuth'] = 'مصادقة MCP عبر OAuth'
VIEW_TERMS['Manage Payslips'] = 'إدارة قسائم الرواتب'
VIEW_TERMS['Manage Return Reasons'] = 'إدارة أسباب الإرجاع'
VIEW_TERMS['Manage Scopes'] = 'إدارة النطاقات'
VIEW_TERMS['Manage your automatic reminders'] = 'إدارة تذكيراتك التلقائية'
VIEW_TERMS['Mark Unpaid'] = 'تعليم كغير مدفوع'
VIEW_TERMS['Mark as To Do'] = 'تعليم كمهمة للتنفيذ'
VIEW_TERMS['Mark as Unpaid'] = 'تعليم كغير مدفوع'
VIEW_TERMS['Maximum gain for the year :'] = 'أقصى مكسب للسنة:'
VIEW_TERMS['Maximum quantity in each package. If the package size is smaller than the total quantity of the product you will get as many new packages as necessary.'] = 'أقصى كمية في كل حزمة. إذا كان حجم الحزمة أصغر من إجمالي كمية المنتج، فستحصل على ما يلزم من حزم جديدة.'
VIEW_TERMS['Meet with'] = 'الاجتماع مع'
VIEW_TERMS['Min - Max Suggestion'] = 'اقتراح الحد الأدنى والأقصى'
VIEW_TERMS['Mine'] = 'خاصتي'
VIEW_TERMS['Minimum days of coverage and order frequency to be achieved by Min and Max stock levels must first be defined for each product.'] = 'يجب أولًا تحديد أدنى أيام التغطية وتكرار الطلب المطلوب تحقيقهما بمستويي المخزون الأدنى والأقصى لكل منتج.'
VIEW_TERMS['Missing Document'] = 'مستند مفقود'
VIEW_TERMS['Motivate employees with a shared leaderboard based on their billable time.'] = 'حمّس الموظفين بترتيب مشترك مبني على وقتهم القابل للفوترة.'
VIEW_TERMS['Multi-Ledgers'] = 'دفاتر متعددة'
VIEW_TERMS['Must require allocation and be selectable in time off requests.'] = 'يجب أن يتطلب تخصيصًا وأن يكون قابلًا للاختيار في طلبات الإجازة.'
VIEW_TERMS['My'] = 'خاصتي'
VIEW_TERMS['My Channels'] = 'قنواتي'
VIEW_TERMS['My Departments'] = 'أقسامي'
VIEW_TERMS['My Opportunities'] = 'فرصي'
VIEW_TERMS['My Projects/Tasks'] = 'مشاريعي ومهامي'
VIEW_TERMS['My Rules'] = 'قواعدي'
VIEW_TERMS['Name (company or person)'] = 'الاسم (شركة أو شخص)'
VIEW_TERMS["Name in the 'Print' menu..."] = 'الاسم في قائمة «طباعة»...'
VIEW_TERMS['Name of Tasks'] = 'اسم المهام'
VIEW_TERMS['Name of the premium pay rule'] = 'اسم قاعدة الأجر الإضافي'
VIEW_TERMS['Negative Number Format'] = 'تنسيق الأرقام السالبة'
VIEW_TERMS['New Depreciation'] = 'إهلاك جديد'
VIEW_TERMS['Next activity'] = 'النشاط التالي'
VIEW_TERMS['No (Direct Expense)'] = 'لا (مصروف مباشر)'
VIEW_TERMS['No Badges granted.'] = 'لم تُمنح أي شارات.'
VIEW_TERMS['No calendar'] = 'لا تقويم'
VIEW_TERMS['No certifications found.'] = 'لا توجد شهادات.'
VIEW_TERMS['No one will be notified'] = 'لن يُبلّغ أحد'
VIEW_TERMS['No option'] = 'لا خيار'
VIEW_TERMS['No related field'] = 'لا حقل مرتبط'
VIEW_TERMS['No related salary rule'] = 'لا قاعدة راتب مرتبطة'
VIEW_TERMS['No scope'] = 'لا نطاق'
VIEW_TERMS['No text message'] = 'لا رسالة نصية'
VIEW_TERMS['Not Joined'] = 'غير منضم'
VIEW_TERMS['Not usable on time entries'] = 'غير قابل للاستخدام على قيود الوقت'
VIEW_TERMS['Notice Period'] = 'مدة الإشعار'
VIEW_TERMS['Notify the salesperson about an upsell opportunity when completed work exceeds'] = 'تنبيه مندوب البيع إلى فرصة بيع إضافي عندما يتجاوز العمل المنجز'
VIEW_TERMS['Number of active users'] = 'عدد المستخدمين النشطين'
VIEW_TERMS['Odoo In-App Purchase'] = 'الشراء داخل تطبيق أودو'
VIEW_TERMS['Only assign if'] = 'التعيين فقط إذا'
VIEW_TERMS['Only non-storable goods lines'] = 'بنود السلع غير المخزّنة فقط'
VIEW_TERMS['Only storable goods lines'] = 'بنود السلع المخزّنة فقط'
VIEW_TERMS['Only the AI clients whose metadata URL (CIMD) is listed below can get OAuth tokens for your MCP server.'] = 'لا يحصل على رموز OAuth لخادم MCP إلا عملاء الذكاء الاصطناعي المدرَج رابط بياناتهم (CIMD) أدناه.'
VIEW_TERMS['Open Employees'] = 'فتح الموظفين'
VIEW_TERMS['Open settings'] = 'فتح الإعدادات'
VIEW_TERMS['Operation Category'] = 'فئة العملية'
VIEW_TERMS['Optional Description...'] = 'وصف اختياري...'
VIEW_TERMS['Optional message'] = 'رسالة اختيارية'
VIEW_TERMS['Permanent Contract'] = 'عقد غير محدد المدة'
VIEW_TERMS['Organize deliveries by dock, assign drivers and vehicles, and print consignment notes.'] = 'نظّم التسليمات حسب الرصيف، وعيّن السائقين والمركبات، واطبع بيانات الشحن.'
VIEW_TERMS['Outstanding'] = 'قائم'
VIEW_TERMS['Overdue Invoices'] = 'فواتير متأخرة'
VIEW_TERMS['Overrun Hours'] = 'الساعات المتجاوزة'
VIEW_TERMS['Overtime Entries'] = 'قيود العمل الإضافي'
VIEW_TERMS['PO Matching'] = 'مطابقة أمر الشراء'
VIEW_TERMS['PO Qty'] = 'كمية أمر الشراء'
VIEW_TERMS['Package ID'] = 'معرّف الحزمة'
VIEW_TERMS['Paid to'] = 'مدفوع إلى'
VIEW_TERMS['Paid:'] = 'مدفوع:'
VIEW_TERMS['Pay Rate'] = 'معدل الأجر'
VIEW_TERMS['Pay Run Name'] = 'اسم دورة الرواتب'
VIEW_TERMS['Pay run'] = 'دورة الرواتب'
VIEW_TERMS['Payment QR Codes'] = 'رموز QR للدفع'
VIEW_TERMS['Payroll Journal'] = 'يومية الرواتب'
VIEW_TERMS['Payslip Status'] = 'حالة قسيمة الراتب'
VIEW_TERMS['Periodic Valuation'] = 'تقييم دوري'
VIEW_TERMS['Post-processed'] = 'معالج لاحقًا'
VIEW_TERMS['Postpone time off after payslip validation'] = 'تأجيل الإجازة بعد تصديق قسيمة الراتب'
VIEW_TERMS['Premium Pays'] = 'الأجور الإضافية'
VIEW_TERMS['Prepare Batch'] = 'تحضير الدفعة'
VIEW_TERMS['Presence depends on the operation category.'] = 'يتوقف الحضور على فئة العملية.'
VIEW_TERMS['Prevent selling without a linked product'] = 'منع البيع بلا منتج مرتبط'
VIEW_TERMS['Preview, the content will be adapted per client'] = 'معاينة، وسيُكيّف المحتوى لكل عميل'
VIEW_TERMS['Previously bought'] = 'مُشترى سابقًا'
VIEW_TERMS['Principals:'] = 'الأصول:'
VIEW_TERMS['Private Task'] = 'مهمة خاصة'
VIEW_TERMS['Private task'] = 'مهمة خاصة'
VIEW_TERMS['Product Barcode'] = 'باركود المنتج'
VIEW_TERMS['Product:'] = 'المنتج:'
VIEW_TERMS['Product: not found'] = 'المنتج: غير موجود'
VIEW_TERMS['Project name'] = 'اسم المشروع'
VIEW_TERMS["Project's Email"] = 'بريد المشروع'
VIEW_TERMS['Provide a description of the Time Type, in which case should it be used'] = 'اكتب وصفًا لنوع الوقت، وفي أي حالة يُستخدم'
VIEW_TERMS["Provide a verbose explanation of the model's purpose..."] = 'اكتب شرحًا مفصلًا لغرض النموذج...'
VIEW_TERMS['Provide additional information about this employee...'] = 'أضف معلومات إضافية عن هذا الموظف...'
VIEW_TERMS['Provide feedback'] = 'إبداء ملاحظات'
VIEW_TERMS['Purchase Accruals:'] = 'استحقاقات الشراء:'
VIEW_TERMS['Qty to Invoice'] = 'الكمية للفوترة'
VIEW_TERMS['Quantity on hand minus outgoing quantity from Sales Orders plus incoming quantity from Purchase Orders'] = 'الكمية المتوفرة ناقص الكمية الصادرة من أوامر البيع زائد الكمية الواردة من أوامر الشراء'
VIEW_TERMS['Quotation for'] = 'عرض سعر لـ'
VIEW_TERMS['Rating Email'] = 'بريد التقييم'
VIEW_TERMS['Re-compute Payslips'] = 'إعادة حساب قسائم الرواتب'
VIEW_TERMS['Reactivate'] = 'إعادة التنشيط'
VIEW_TERMS['Real Costs'] = 'التكاليف الفعلية'
VIEW_TERMS['Reassign To'] = 'إعادة التعيين إلى'
VIEW_TERMS['Received quantity is less than the expected quantity for transfer'] = 'الكمية المستلمة أقل من الكمية المتوقعة للتحويل'
VIEW_TERMS['Redirect URIs'] = 'روابط إعادة التوجيه'
VIEW_TERMS['Ref:'] = 'المرجع:'
VIEW_TERMS['Regular allocation'] = 'تخصيص اعتيادي'
VIEW_TERMS['Reject this quotation'] = 'رفض عرض السعر هذا'
VIEW_TERMS['Related Items'] = 'البنود المرتبطة'
VIEW_TERMS['Related Salary Rule'] = 'قاعدة الراتب المرتبطة'
VIEW_TERMS['Reminder details'] = 'تفاصيل التذكير'
VIEW_TERMS['Remove Me'] = 'إزالتي'
VIEW_TERMS["Remove from the 'Print' menu"] = 'إزالة من قائمة «طباعة»'
VIEW_TERMS['Remove lines'] = 'إزالة البنود'
VIEW_TERMS['Replace the default SFU client bundle, it should be compatible with the SFU server you are using'] = 'استبدل حزمة عميل SFU الافتراضية، ويجب أن تكون متوافقة مع خادم SFU المستخدم'
VIEW_TERMS['Requested On'] = 'طُلب في'
VIEW_TERMS["Reset to today's date to recompute expected arrival based on available lead time                                     and previous information from the RFQ."] = 'أعد التعيين إلى تاريخ اليوم لإعادة حساب الوصول المتوقع بناءً على مدة التوريد المتاحة والمعلومات السابقة من طلب عرض السعر.'
VIEW_TERMS['Restriction globally applied'] = 'تقييد مطبّق عمومًا'
VIEW_TERMS['Restrictions'] = 'التقييدات'
VIEW_TERMS['Result Package ID'] = 'معرّف حزمة النتيجة'
VIEW_TERMS['Reversal Entries'] = 'قيود عكسية'
VIEW_TERMS['Review Expenses'] = 'مراجعة النفقات'
VIEW_TERMS['Review Request'] = 'طلب مراجعة'
VIEW_TERMS['Room or Location'] = 'الغرفة أو الموقع'
VIEW_TERMS['Run Auto Reconciliation'] = 'تشغيل التسوية التلقائية'
VIEW_TERMS['SQL density'] = 'كثافة استعلامات SQL'
VIEW_TERMS['SQL queries'] = 'استعلامات SQL'
VIEW_TERMS['SSCC:'] = 'رمز SSCC:'
VIEW_TERMS['Salary Rate (%)'] = 'معدل الراتب (%)'
VIEW_TERMS['Sale Accruals:'] = 'استحقاقات البيع:'
VIEW_TERMS['Sales Availability Time'] = 'وقت التوفر للبيع'
VIEW_TERMS['Sales Items'] = 'بنود البيع'
VIEW_TERMS['Sales Order for'] = 'أمر بيع لـ'
VIEW_TERMS['Same as the asset'] = 'كما في الأصل'
VIEW_TERMS['Save as SMS Template'] = 'الحفظ كقالب رسالة نصية'
VIEW_TERMS['Save as attachment'] = 'الحفظ كمرفق'
VIEW_TERMS['Scrapped Lots'] = 'التشغيلات التالفة'
VIEW_TERMS['Search Batch Transfer'] = 'البحث في التحويلات المجمّعة'
VIEW_TERMS['Search Payroll Warning'] = 'البحث في تنبيهات الرواتب'
VIEW_TERMS['Search Payslip Adjustment'] = 'البحث في تسويات قسائم الرواتب'
VIEW_TERMS['Search Time Type'] = 'البحث في أنواع الوقت'
VIEW_TERMS['Search a product'] = 'البحث عن منتج'
VIEW_TERMS['Section Name'] = 'اسم القسم'
VIEW_TERMS['Section Templates'] = 'قوالب الأقسام'
VIEW_TERMS['Section title'] = 'عنوان القسم'
VIEW_TERMS['See Parent Task'] = 'عرض المهمة الأم'
VIEW_TERMS['Seized amount configuration'] = 'تهيئة المبلغ المحتجز'
VIEW_TERMS['Select Bill...'] = 'اختر فاتورة...'
VIEW_TERMS['Select Customer'] = 'اختر عميلًا'
VIEW_TERMS['Select Field:'] = 'اختر حقلًا:'
VIEW_TERMS['Select Recipients...'] = 'اختر مستلمين...'
VIEW_TERMS['Select Tags'] = 'اختر وسومًا'
VIEW_TERMS['Select a Customer'] = 'اختر عميلًا'
VIEW_TERMS['Select a Product...'] = 'اختر منتجًا...'
VIEW_TERMS['Select a company for this Pay Run'] = 'اختر شركة لدورة الرواتب هذه'
VIEW_TERMS['Select a department'] = 'اختر قسمًا'
VIEW_TERMS['Select a record'] = 'اختر سجلًا'
VIEW_TERMS['Select a structure'] = 'اختر هيكلًا'
VIEW_TERMS['Select a structure type'] = 'اختر نوع هيكل'
VIEW_TERMS['Select employee type'] = 'اختر نوع الموظف'
VIEW_TERMS['Select locations you want to group'] = 'اختر المواقع التي تريد تجميعها'
VIEW_TERMS['Select product categories you want to group'] = 'اختر فئات المنتجات التي تريد تجميعها'
VIEW_TERMS['Select the pay structure'] = 'اختر هيكل الأجور'
VIEW_TERMS["Select the time types considered in the rule's computation"] = 'اختر أنواع الوقت التي تُحتسب في القاعدة'
VIEW_TERMS['Select who can access'] = 'اختر من يمكنه الوصول'
VIEW_TERMS['Selectable on'] = 'قابل للاختيار على'
VIEW_TERMS['Send Date'] = 'تاريخ الإرسال'
VIEW_TERMS['Send Digest'] = 'إرسال الملخص'
VIEW_TERMS['Send GIFs'] = 'إرسال صور GIF'
VIEW_TERMS['Send a Sample Digest'] = 'إرسال ملخص تجريبي'
VIEW_TERMS['Send and archive'] = 'الإرسال والأرشفة'
VIEW_TERMS['Send invoices and payment reminders by post'] = 'إرسال الفواتير وتذكيرات الدفع بالبريد'
VIEW_TERMS['Send reminders for invoices and customer statement'] = 'إرسال تذكيرات الفواتير وكشف حساب العميل'
VIEW_TERMS['Separated (one per tab)'] = 'منفصل (واحد لكل تبويب)'
VIEW_TERMS['Set All to Draft'] = 'تعيين الكل كمسودة'
VIEW_TERMS['Set a billable time target for each employee. Their billable time is highlighted when they fall below their target.'] = 'حدّد مستهدف وقت قابل للفوترة لكل موظف. ويُبرز وقته القابل للفوترة عندما يقل عن مستهدفه.'
VIEW_TERMS['Set a technical name to call the report in the code'] = 'حدّد اسمًا تقنيًا لاستدعاء التقرير في الكود'
VIEW_TERMS['Set employee targets'] = 'تحديد مستهدفات الموظفين'
VIEW_TERMS['Set the name of the file that will be saved on the computer'] = 'حدّد اسم الملف الذي سيُحفظ على الحاسوب'
VIEW_TERMS['Set up activity types and use activity plans to assign multiple activities'] = 'هيّئ أنواع الأنشطة واستخدم خطط الأنشطة لتعيين عدة أنشطة'
VIEW_TERMS['Sets in which scope this group appears on the users access rights page'] = 'يحدّد النطاق الذي تظهر فيه هذه المجموعة في صفحة صلاحيات المستخدمين'
VIEW_TERMS['Share GIFs in your conversations using the Klipy API.'] = 'شارك صور GIF في محادثاتك عبر واجهة Klipy.'
VIEW_TERMS['Show To All Employees'] = 'العرض لكل الموظفين'
VIEW_TERMS['Show product images on your PDF and online quotes.'] = 'اعرض صور المنتجات في عروض السعر بصيغة PDF وعلى الإنترنت.'
VIEW_TERMS['Show to all companies'] = 'العرض لكل الشركات'
VIEW_TERMS['Simplify tax filing. Automate return preparation.'] = 'بسّط الإقرار الضريبي. وآلِ إعداد الإقرارات.'
VIEW_TERMS['Sold Qty'] = 'الكمية المبيعة'
VIEW_TERMS['Some moves have zero demand quantity.'] = 'بعض الحركات بكمية طلب صفرية.'
VIEW_TERMS['Source Leaves'] = 'الإجازات المصدر'
VIEW_TERMS['Space on top'] = 'مسافة في الأعلى'
VIEW_TERMS['Split Journal Item'] = 'تقسيم بند اليومية'
VIEW_TERMS['Stage Analysis'] = 'تحليل المراحل'
VIEW_TERMS['Stage Chart'] = 'مخطط المراحل'
VIEW_TERMS['State / Province...'] = 'المحافظة / الولاية...'
VIEW_TERMS['Statements to Review'] = 'كشوف بانتظار المراجعة'
VIEW_TERMS['Stock Account'] = 'حساب المخزون'
VIEW_TERMS['Stock Batch Transfer'] = 'تحويل مخزون مجمّع'
VIEW_TERMS['Sub-Assets'] = 'الأصول الفرعية'
VIEW_TERMS['Subsection title'] = 'عنوان القسم الفرعي'
VIEW_TERMS['Suffix (e.g. monthly, ...)'] = 'اللاحقة (مثال: شهري، ...)'
VIEW_TERMS['Summary:'] = 'الملخص:'
VIEW_TERMS['Tax Closing Rounding'] = 'تقريب إغلاق الضريبة'
VIEW_TERMS['Tells whether this time type can be selected as time off or not'] = 'يبيّن ما إذا كان هذا النوع من الوقت قابلًا للاختيار كإجازة'
VIEW_TERMS['Tells whether this time type can be selected in working schedules or not'] = 'يبيّن ما إذا كان هذا النوع من الوقت قابلًا للاختيار في جداول العمل'
VIEW_TERMS['Temporal (experimental)'] = 'زمني (تجريبي)'
VIEW_TERMS['Test Print'] = 'طباعة تجريبية'
VIEW_TERMS['Thanks,'] = 'شكرًا،'
VIEW_TERMS['The'] = 'الـ'
VIEW_TERMS['The VAT balance is'] = 'رصيد القيمة المضافة هو'
VIEW_TERMS['The day after departure'] = 'اليوم التالي للمغادرة'
VIEW_TERMS['The departure process has been completed on'] = 'اكتملت إجراءات المغادرة في'
VIEW_TERMS['The expense existing bill is not linked, please reference it before approving.'] = 'فاتورة النفقة القائمة غير مرتبطة، فاربطها قبل الاعتماد.'
VIEW_TERMS['The final calculated balance ('] = 'الرصيد النهائي المحسوب ('
VIEW_TERMS["The first word of the email subject did not correspond to any product code. You'll have to set the product manually on the expense."] = 'لم تطابق أول كلمة في موضوع البريد أي رمز منتج. سيلزمك تحديد المنتج يدويًا على النفقة.'
VIEW_TERMS['The following approved expenses have similar employee, amount and product than some expenses of this report. Please verify this report does not contain duplicates.'] = 'النفقات المعتمدة التالية تشترك في الموظف والمبلغ والمنتج مع بعض نفقات هذا التقرير. تأكد من أن التقرير لا يحتوي تكرارًا.'
VIEW_TERMS['The ordered quantity and unit price have been updated.'] = 'حُدّثت الكمية المطلوبة وسعر الوحدة.'
VIEW_TERMS['The redirect URIs one per line'] = 'روابط إعادة التوجيه، رابط في كل سطر'
VIEW_TERMS['The rule will automatically apply to all times entries for matching employees.'] = 'ستُطبّق القاعدة تلقائيًا على كل قيود الوقت للموظفين المطابقين.'
VIEW_TERMS["The server couldn't understand the request."] = 'لم يستطع الخادم فهم الطلب.'
VIEW_TERMS['The time off type created for the deficit. Must not require allocation. The output unit may be finer than the condition unit (e.g. hour output on a day leave trims the source to sub-day).'] = 'نوع الإجازة المُنشأ للنقص. يجب ألا يتطلب تخصيصًا. وقد تكون وحدة المخرج أدق من وحدة الشرط (مثلًا مخرج بالساعة على إجازة باليوم يقتطع المصدر إلى أجزاء من اليوم).'
VIEW_TERMS['The time off type created for the excess. Must not require allocation. The output unit may be finer than the condition unit (e.g. hour output on a day leave trims the source to sub-day).'] = 'نوع الإجازة المُنشأ للفائض. يجب ألا يتطلب تخصيصًا. وقد تكون وحدة المخرج أدق من وحدة الشرط (مثلًا مخرج بالساعة على إجازة باليوم يقتطع المصدر إلى أجزاء من اليوم).'
VIEW_TERMS['The unit price has been updated.'] = 'حُدّث سعر الوحدة.'
VIEW_TERMS['There is at least one employee version ulterior to the selected increase date that will also be impacted by the salary increase.'] = 'توجد نسخة سجل موظف واحدة على الأقل لاحقة لتاريخ الزيادة المحدد، وستتأثر هي أيضًا بزيادة الراتب.'
VIEW_TERMS['They should be carried over.'] = 'يجب ترحيلها.'
VIEW_TERMS['They should be lost (reset).'] = 'يجب إسقاطها (إعادة تعيين).'
VIEW_TERMS["This Report uses a custom user-defined 'Group By' value."] = 'يستخدم هذا التقرير قيمة «تجميع حسب» مخصصة حدّدها المستخدم.'
VIEW_TERMS['This Time Type has been manually updated. It will no longer be updated by our system.'] = 'حُدّث نوع الوقت هذا يدويًا. ولن يحدّثه نظامنا بعد الآن.'
VIEW_TERMS['This action will delete the departure entirely. Are you sure you want to proceed?'] = 'سيحذف هذا الإجراء المغادرة بالكامل. هل تريد بالتأكيد المتابعة؟'
VIEW_TERMS['This expense exceeds the limit of'] = 'تتجاوز هذه النفقة حد'
VIEW_TERMS['This payslip is draft. This is not a legal document.'] = 'قسيمة الراتب هذه مسودة. وهي ليست مستندًا قانونيًا.'
VIEW_TERMS['This rule has been manually created by a user. It will not be updated by our system.'] = 'أنشأ مستخدم هذه القاعدة يدويًا. ولن يحدّثها نظامنا.'
VIEW_TERMS['This rule has been manually updated. It will no longer be updated by our system.'] = 'حُدّثت هذه القاعدة يدويًا. ولن يحدّثها نظامنا بعد الآن.'
VIEW_TERMS['This rule parameter has been manually created by a user. It will not be updated by our system.'] = 'أنشأ مستخدم معيار القاعدة هذا يدويًا. ولن يحدّثه نظامنا.'
VIEW_TERMS['This rule parameter has been manually updated. It will no longer be updated by our system.'] = 'حُدّث معيار القاعدة هذا يدويًا. ولن يحدّثه نظامنا بعد الآن.'
VIEW_TERMS['This will create a new employee record for'] = 'سيُنشئ هذا سجل موظف جديدًا لـ'
VIEW_TERMS['This will create a new pay run with reverted and corrected payslips. Are you sure you want to proceed?'] = 'سيُنشئ هذا دورة رواتب جديدة بقسائم معكوسة ومصحّحة. هل تريد بالتأكيد المتابعة؟'
VIEW_TERMS['This will create a new schedule copy and automatically reassign it to the employee you navigated from. Continue?'] = 'سيُنشئ هذا نسخة جدول جديدة ويعيد تعيينها تلقائيًا للموظف الذي جئت منه. أتريد المتابعة؟'
VIEW_TERMS['This will detach the selected payslip(s) from the pay run and send them to Off-Cycle. Are you sure?'] = 'سيفصل هذا قسائم الرواتب المحددة عن دورة الرواتب ويحوّلها إلى خارج الدورة. هل أنت متأكد؟'
VIEW_TERMS['This will remove:'] = 'سيؤدي هذا إلى إزالة:'
VIEW_TERMS['This working schedule is shared across'] = 'جدول العمل هذا مشترك بين'
VIEW_TERMS['Time Spent on Sub-tasks:'] = 'الوقت المنقضي على المهام الفرعية:'
VIEW_TERMS['Time Type'] = 'نوع الوقت'
VIEW_TERMS['Time Type Approval'] = 'اعتماد نوع الوقت'
VIEW_TERMS['To Assign'] = 'بانتظار التعيين'
VIEW_TERMS['To Defer'] = 'بانتظار الترحيل'
VIEW_TERMS['To Review or Draft'] = 'بانتظار المراجعة أو مسودة'
VIEW_TERMS['Tokens'] = 'الرموز'
VIEW_TERMS['Topic'] = 'الموضوع'
VIEW_TERMS['Total Basic'] = 'إجمالي الأساسي'
VIEW_TERMS['Total CTA'] = 'إجمالي التكلفة الإجمالية'
VIEW_TERMS['Total Delivered'] = 'إجمالي المسلّم'
VIEW_TERMS['Total Delivered Qty'] = 'إجمالي الكمية المسلّمة'
VIEW_TERMS['Total Due:'] = 'إجمالي المستحق:'
VIEW_TERMS['Total Free To Use'] = 'إجمالي المتاح للاستخدام'
VIEW_TERMS['Total Gross'] = 'الإجمالي قبل الاستقطاعات'
VIEW_TERMS['Total Hours Spent'] = 'إجمالي الساعات المنقضية'
VIEW_TERMS['Total Invoiced Qty'] = 'إجمالي الكمية المفوترة'
VIEW_TERMS['Total Net'] = 'الإجمالي الصافي'
VIEW_TERMS['Total Rounding Accounts:'] = 'حسابات التقريب الإجمالية:'
VIEW_TERMS['Total Sold'] = 'إجمالي المبيع'
VIEW_TERMS['Total Sold Qty'] = 'إجمالي الكمية المبيعة'
VIEW_TERMS['Total With Conversion'] = 'الإجمالي بعد التحويل'
VIEW_TERMS['Tracked Goods'] = 'سلع متتبّعة'
VIEW_TERMS['Tracking Behavior'] = 'سلوك التتبّع'
VIEW_TERMS['Transfer Display Name'] = 'اسم التحويل المعروض'
VIEW_TERMS['Transfer:'] = 'التحويل:'
VIEW_TERMS['Translate Messages'] = 'ترجمة الرسائل'
VIEW_TERMS['Translate customer messages using the Google Translate API'] = 'ترجمة رسائل العملاء عبر واجهة ترجمة Google'
VIEW_TERMS['Trust bank account'] = 'اعتماد الحساب البنكي كموثوق'
VIEW_TERMS['Unbatch Transfer'] = 'إخراج التحويل من الدفعة'
VIEW_TERMS['Uninstallation'] = 'إلغاء التثبيت'
VIEW_TERMS['Uninstalling modules can be risky. We recommend to try it on a testing environment first.'] = 'قد يكون إلغاء تثبيت الوحدات محفوفًا بالمخاطر. ننصح بتجربته في بيئة اختبار أولًا.'
VIEW_TERMS['Unit/Base'] = 'الوحدة/الأساس'
VIEW_TERMS['Unless previously specified by the source document, this will be the default shipping policy for this operation type.'] = 'ما لم يحدّده المستند المصدر سابقًا، فستكون هذه سياسة الشحن الافتراضية لهذا النوع من العمليات.'
VIEW_TERMS['Unmatched'] = 'غير مطابق'
VIEW_TERMS['Untracked Goods'] = 'سلع غير متتبّعة'
VIEW_TERMS['Update Stage'] = 'تحديث المرحلة'
VIEW_TERMS["Usable as payslip input or salary adjustment; the value is exposed to rule computations as inputs['code']."] = "قابل للاستخدام كمدخل في قسيمة الراتب أو كتسوية راتب؛ وتُتاح القيمة لحسابات القواعد باسم inputs['code']."
VIEW_TERMS['Use fixed-price and cost-based services and materials for re-invoicing'] = 'استخدم الخدمات والمواد بسعر ثابت أو على أساس التكلفة لإعادة الفوترة'
VIEW_TERMS["Use report's 'Group By'"] = 'استخدام «تجميع حسب» الخاص بالتقرير'
VIEW_TERMS['Use your own SFU or ICE servers for video calls'] = 'استخدم خوادم SFU أو ICE الخاصة بك لمكالمات الفيديو'
VIEW_TERMS['User Timezone'] = 'المنطقة الزمنية للمستخدم'
VIEW_TERMS['Usual Closing Date'] = 'تاريخ الإغلاق المعتاد'
VIEW_TERMS['Usual Work Location'] = 'موقع العمل المعتاد'
VIEW_TERMS['Verify VAT numbers using the European VIES service'] = 'التحقق من الأرقام الضريبية عبر خدمة VIES الأوروبية'
VIEW_TERMS['View Account Move'] = 'عرض القيد المحاسبي'
VIEW_TERMS['View Employees'] = 'عرض الموظفين'
VIEW_TERMS['View Meeting'] = 'عرض الاجتماع'
VIEW_TERMS['View: can access tasks and send messages.'] = 'العرض: يمكنه الوصول إلى المهام وإرسال الرسائل.'
VIEW_TERMS['Visible to all groups'] = 'مرئي لكل المجموعات'
VIEW_TERMS['Visible to all records'] = 'مرئي لكل السجلات'
VIEW_TERMS['Warning Title'] = 'عنوان التنبيه'
VIEW_TERMS['Warning description'] = 'وصف التنبيه'
VIEW_TERMS['What should happen to the unused accrued time?'] = 'ما الذي يحدث للوقت المستحق غير المستخدم؟'
VIEW_TERMS['When should unused accrued time be reset/carried over?'] = 'متى يُعاد تعيين الوقت المستحق غير المستخدم أو يُرحّل؟'
VIEW_TERMS['Whether the report is saved as attachment when it is printed'] = 'ما إذا كان التقرير يُحفظ كمرفق عند طباعته'
VIEW_TERMS['Work location'] = 'موقع العمل'
VIEW_TERMS['Work times'] = 'أوقات العمل'
VIEW_TERMS['Write here any other information related to this vehicle to show in salary configurator'] = 'اكتب هنا أي معلومات أخرى عن هذه المركبة لتظهر في مُهيّئ الراتب'
VIEW_TERMS['Write note to post in the chatter of the record...'] = 'اكتب ملاحظة لنشرها في سجل محادثات السجل...'
VIEW_TERMS['Yes (Match to Bill)'] = 'نعم (مطابقة بالفاتورة)'
VIEW_TERMS["You are not assigned to any employee in the current company. Therefore, you can't request time off allocations for yourself."] = 'لست مرتبطًا بأي موظف في الشركة الحالية، فلا يمكنك طلب تخصيصات إجازة لنفسك.'
VIEW_TERMS["You are not assigned to any employee in the current company. Therefore, you can't request time off for yourself."] = 'لست مرتبطًا بأي موظف في الشركة الحالية، فلا يمكنك طلب إجازة لنفسك.'
VIEW_TERMS['You currently have'] = 'لديك حاليًا'
VIEW_TERMS['You will be redirected to'] = 'ستُحوَّل إلى'
VIEW_TERMS['Your'] = 'الخاص بك'
VIEW_TERMS['Your company'] = 'شركتك'
VIEW_TERMS['Your job position has a limit of'] = 'لوظيفتك حد يبلغ'
VIEW_TERMS['Your order is being processed.'] = 'جارٍ معالجة أمرك.'
VIEW_TERMS['Your parcel must be sent to this address:'] = 'يجب إرسال شحنتك إلى هذا العنوان:'
VIEW_TERMS['Your password'] = 'كلمة مرورك'
VIEW_TERMS['Your payment is being processed.'] = 'جارٍ معالجة دفعتك.'
VIEW_TERMS['Zero Demand Warning'] = 'تنبيه الطلب الصفري'
VIEW_TERMS['[Draft]'] = '[مسودة]'
VIEW_TERMS['access expires after:'] = 'ينتهي الوصول بعد:'
VIEW_TERMS['and no backorder is planned. Manual action may be needed.'] = 'ولا يوجد أمر متأخر مخطط. قد يلزم إجراء يدوي.'
VIEW_TERMS['assigned)'] = 'معيّن)'
VIEW_TERMS["been affected by this version's changes."] = 'تأثّر بتغييرات هذه النسخة.'
VIEW_TERMS['defined for this job position.'] = 'محدد لهذه الوظيفة.'
VIEW_TERMS['due to prior VAT credit.'] = 'بسبب رصيد قيمة مضافة سابق.'
VIEW_TERMS['e.g. ATT, PTO, STO, OT, RW, ...'] = 'مثال: ATT، PTO، STO، OT، RW، ...'
VIEW_TERMS['e.g. Email'] = 'مثال: البريد الإلكتروني'
VIEW_TERMS['e.g. Engineering, Commerce, Business Administration, ...'] = 'مثال: الهندسة، التجارة، إدارة الأعمال، ...'
VIEW_TERMS['e.g. General'] = 'مثال: عام'
VIEW_TERMS['e.g. HR Group'] = 'مثال: مجموعة الموارد البشرية'
VIEW_TERMS['e.g. In Progress'] = 'مثال: قيد التنفيذ'
VIEW_TERMS['e.g. London'] = 'مثال: الكويت'
VIEW_TERMS['e.g. Meal Vouchers'] = 'مثال: بدل الوجبات'
VIEW_TERMS['e.g. Paid Time Off, Sick Leave, Work From Home'] = 'مثال: إجازة مدفوعة، إجازة مرضية، العمل من المنزل'
VIEW_TERMS['e.g. Sales Order'] = 'مثال: أمر بيع'
VIEW_TERMS['e.g. Sales operations'] = 'مثال: عمليات البيع'
VIEW_TERMS['e.g. Time Type (From validity start to validity end / no limit)'] = 'مثال: نوع الوقت (من بداية الصلاحية إلى نهايتها / بلا حد)'
VIEW_TERMS['e.g. Time type (From validity start to validity end / no limit)'] = 'مثال: نوع الوقت (من بداية الصلاحية إلى نهايتها / بلا حد)'
VIEW_TERMS['eg. Sickness, Paid time off, Unpaid, ...'] = 'مثال: مرض، إجازة مدفوعة، غير مدفوعة، ...'
VIEW_TERMS['employees at the selected date.'] = 'موظفًا في التاريخ المحدد.'
VIEW_TERMS['for this expense. You may not be fully reimbursed!'] = 'لهذه النفقة. قد لا تُسترد المبلغ بالكامل!'
VIEW_TERMS['incl.'] = 'شاملًا'
VIEW_TERMS['is already paid on this invoice, please make sure to not pay twice.'] = 'مدفوع بالفعل على هذه الفاتورة، فتأكد من عدم الدفع مرتين.'
VIEW_TERMS['of the hours sold.'] = 'من الساعات المبيعة.'
VIEW_TERMS['tax excl.)'] = 'قبل الضريبة)'
VIEW_TERMS['team.'] = 'الفريق.'
VIEW_TERMS['the website administrator.'] = 'مدير الموقع.'
VIEW_TERMS['to access your Odoo database?'] = 'للوصول إلى قاعدة بيانات أودو الخاصة بك؟'
VIEW_TERMS['to enable them.'] = 'لتمكينها.'
VIEW_TERMS['to pay this amount.'] = 'لدفع هذا المبلغ.'
VIEW_TERMS['with the same category, date, amount, and employee already exists.'] = 'بالفئة والتاريخ والمبلغ والموظف نفسها موجود بالفعل.'

# Demo values, protocol names and sample identifiers inside views.
SKIP |= {
    'POEdit',
    'POP',
    'Python',
    'SID',
    'SSL',
    'STUN',
    'TURN',
    'OS',
    'Mapbox',
    'English',
    'Gujarat',
    'Audrey Peterson',
    'Frames + sql (Combined)',
    'YYYY-MM-DD HH:MM:SS',
    'demo@email.com',
    'www.demo.com',
    'name@example.com',
    'factur-x.xml',
    'onboarding.onboarding.step',
    'http://www.twitter.com/',
    'e.g. module_name.report_name',
    'e.g. https://claude.ai/oauth/mcp-oauth-client-metadata',
    'e.g. email@domain.com, domain.com',
    'e.g. Acme Corporation',
    'e.g. Bank of America',
    'e.g. Claude Desktop',
    'e.g. Lumber Inc or Brandon Freeman',
    'e.g. "Odoo MCP"',
    'employees →',
}

# Third view batch: the inner chunks that splitting a markup-bearing term
# exposes. Keyed on the whitespace-collapsed source; the translator tries the
# exact string first and then the collapsed one, so either form matches.
SKIP.update({
    'A',
    'C',
    'R',
    'U',
    'W',
    'X',
    'Idx',
    'Seq',
    'Ro',
    'Rq',
    'Tr',
    'FROM',
    'TO',
    'SN/LN',
    'XML ID',
    '-&gt;',
    'MCP (Model Context Protocol)',
    '(html)',
    '(json)',
    'UserError',
    'Command',
    '(MacOs)',
    '(Windows/Linux)',
    'Alt + Shift + T',
    'Ctrl + Shift + T',
    '{NNN}',
    '{NNNDD}',
    'OBTRETU',
    'float_compare()',
    'name, size',
    'partner_id.company_id.name',
    'date,datetime,dateutil,relativedelta',
    '#tags:',
    '@user:',
    'headers = {',
    'url = "',
    'action = {...}',
    '_logger.info(message)',
    "ai['result'] = ...",
    "log(message, level='info')",
    'mcp_key = os.environ["ODOO_MCP_KEY"]',
    '"Authorization": f"bearer {mcp_key}",',
    '"Content-Type": "application/json",',
    '# Store the API key securely, not in the code.',
    "env['ir.cron']._notify_progress(done=task_done_count, remaining=task_remaining_count)",
    "for record in self: record['size'] = len(record.name)",
    "partner_name = record.name + '_code' env['res.partner'].create({'name': partner_name})",
    'Three Seater Sofa with Lounger in Steel Grey Colour',
    'Four person modern office workstation',
})
VIEW_TERMS['this page and come back here to set up the feature.'] = 'هذه الصفحة ثم عد إلى هنا لإعداد الميزة.'
VIEW_TERMS['this page and come back here to choose your Geo Provider.'] = 'هذه الصفحة ثم عد إلى هنا لاختيار مزوّد الخدمة الجغرافية.'
VIEW_TERMS['this page and come back here to set up Cloudflare turnstile.'] = 'هذه الصفحة ثم عد إلى هنا لإعداد Cloudflare turnstile.'
VIEW_TERMS['this page and come back here to set up Google Places API key'] = 'هذه الصفحة ثم عد إلى هنا لإعداد مفتاح Google Places API'
VIEW_TERMS['this page and come back here to set up reCaptcha.'] = 'هذه الصفحة ثم عد إلى هنا لإعداد reCaptcha.'
VIEW_TERMS[') added you as a follower.'] = ') أضافك كمتابع.'
VIEW_TERMS[', etc.'] = '، إلخ.'
VIEW_TERMS[', like'] = '، مثل'
VIEW_TERMS['/ hour'] = '/ ساعة'
VIEW_TERMS['/ year'] = '/ سنة'
VIEW_TERMS['/ day'] = '/ يوم'
VIEW_TERMS['/ week'] = '/ أسبوع'
VIEW_TERMS['/ quarter'] = '/ ربع سنة'
VIEW_TERMS['/ half-month'] = '/ نصف شهر'
VIEW_TERMS['/ half-year'] = '/ نصف سنة'
VIEW_TERMS['/ two months'] = '/ شهران'
VIEW_TERMS['/ two weeks'] = '/ أسبوعان'
VIEW_TERMS['€ / Day'] = '€ / يوم'
VIEW_TERMS['€ / Hour'] = '€ / ساعة'
VIEW_TERMS['fall outside the typical range.'] = 'تقع خارج النطاق المعتاد.'
VIEW_TERMS['into this one.'] = 'في هذا.'
VIEW_TERMS['action instead.'] = 'بدلًا من ذلك.'
VIEW_TERMS['to reflect your preferred workflow.'] = 'لتوافق سياق عملك المفضل.'
VIEW_TERMS['to this Python expression:'] = 'إلى تعبير Python هذا:'
VIEW_TERMS['button, or send an email to'] = 'أو أرسل بريدًا إلكترونيًا إلى'
VIEW_TERMS['popular pages?'] = 'الصفحات الأكثر زيارة؟'
VIEW_TERMS['private tasks.'] = 'مهام خاصة.'
VIEW_TERMS['make this database a demo database.'] = 'اجعل قاعدة البيانات هذه قاعدة بيانات تجريبية.'
VIEW_TERMS['do not contain translatable terms.'] = 'لا تحتوي على مصطلحات قابلة للترجمة.'
VIEW_TERMS['does not contain translatable terms.'] = 'لا يحتوي على مصطلحات قابلة للترجمة.'
VIEW_TERMS['are critical and will produce an invalid file.'] = 'حرجة وستنتج ملفًا غير صالح.'
VIEW_TERMS['already exists for this period. Posting this entry will replace it.'] = 'موجود بالفعل لهذه الفترة. سيؤدي ترحيل هذا القيد إلى استبداله.'
VIEW_TERMS['because you have contacted it too many times in the last few minutes.'] = 'لأنك تواصلت معه مرات كثيرة في الدقائق الأخيرة.'
VIEW_TERMS['day(s) before'] = 'يوم (أيام) قبل'
VIEW_TERMS['days / year'] = 'يوم / سنة'
VIEW_TERMS['days After'] = 'يومًا بعد'
VIEW_TERMS['days after issue.'] = 'يومًا بعد الإصدار.'
VIEW_TERMS['days before end of contract.'] = 'يومًا قبل نهاية العقد.'
VIEW_TERMS['days before expiration of the Work Permit.'] = 'يومًا قبل انتهاء إذن العمل.'
VIEW_TERMS['hours:'] = 'ساعات:'
VIEW_TERMS['min:'] = 'دقيقة:'
VIEW_TERMS['password:'] = 'كلمة المرور:'
VIEW_TERMS['inclusive, to make them immutable'] = 'شاملًا، لجعلها غير قابلة للتعديل'
VIEW_TERMS['pending approval, from:'] = 'في انتظار الموافقة، من:'
VIEW_TERMS['payslips have been affected by this past salary increase and may need to be corrected.'] = 'قسيمة راتب تأثرت بزيادة الراتب السابقة هذه وقد تحتاج إلى تصحيح.'
VIEW_TERMS['or to specify the country code.'] = 'أو لتحديد رمز الدولة.'
VIEW_TERMS['is requesting access to your Odoo account for'] = 'يطلب الوصول إلى حساب Odoo الخاص بك من أجل'
VIEW_TERMS['file encoding, please be sure to view and edit using the same encoding.'] = 'ترميز الملف، تأكد من العرض والتعديل باستخدام الترميز نفسه.'
VIEW_TERMS['show these digits as zeroes.'] = 'إظهار هذه الأرقام كأصفار.'
VIEW_TERMS['The field'] = 'الحقل'
VIEW_TERMS['(Python module)'] = '(وحدة Python)'
VIEW_TERMS['Available variables:'] = 'المتغيرات المتاحة:'
VIEW_TERMS['(the set of records to compute)'] = '(مجموعة السجلات المراد حسابها)'
VIEW_TERMS['Computed fields are defined with the fields'] = 'تُعرَّف الحقول المحسوبة بالحقول'
VIEW_TERMS[': environment on which the action is triggered'] = ': البيئة التي يُشغَّل فيها الإجراء'
VIEW_TERMS[': model of the record on which the action is triggered; is a void recordset'] = ': موديل السجل الذي يُشغَّل عليه الإجراء؛ مجموعة سجلات فارغة'
VIEW_TERMS[': useful Python libraries'] = ': مكتبات Python المفيدة'
VIEW_TERMS[': dict containing the computed inputs.'] = ': قاموس يحتوي على المدخلات المحسوبة.'
VIEW_TERMS[': dict containing the computed salary rule categories (sum of amount of all rules belonging to that category).'] = ': قاموس يحتوي على فئات قواعد الراتب المحسوبة (مجموع مبالغ كل القواعد التابعة لتلك الفئة).'
VIEW_TERMS[': dict containing the computed worked days'] = ': قاموس يحتوي على أيام العمل المحسوبة'
VIEW_TERMS[': dict containing the rules amounts, quantities, rates and totals (previously computed)'] = ': قاموس يحتوي على مبالغ القواعد وكمياتها ومعدلاتها وإجمالياتها (المحسوبة سابقًا)'
VIEW_TERMS[': hr.employee object'] = ': كائن hr.employee'
VIEW_TERMS[': hr.payslip object'] = ': كائن hr.payslip'
VIEW_TERMS[': hr.version object'] = ': كائن hr.version'
VIEW_TERMS[': res.company object'] = ': كائن res.company'
VIEW_TERMS[': utility function to compare floats based on a specific precision'] = ': دالة مساعدة لمقارنة الأعداد العشرية بدقة محددة'
VIEW_TERMS[': action to open on click'] = ': الإجراء الذي يُفتح عند النقر'
VIEW_TERMS[': boolean True if the rule should be calculated, False otherwise'] = ': قيمة منطقية True إذا كان يجب حساب القاعدة، وFalse فيما عدا ذلك'
VIEW_TERMS[': dict to add in the context of action'] = ': قاموس يُضاف إلى سياق الإجراء'
VIEW_TERMS[': exception class for raising user-facing warning messages'] = ': فئة الاستثناء لإظهار رسائل التحذير للمستخدم'
VIEW_TERMS[': float, base amount of the rule'] = ': عدد عشري، المبلغ الأساسي للقاعدة'
VIEW_TERMS[': logger to emit messages in server logs'] = ': المُسجِّل لكتابة الرسائل في سجلات الخادم'
VIEW_TERMS[': logging function to record debug information in'] = ': دالة التسجيل لتدوين معلومات التصحيح في'
VIEW_TERMS[': number of issues'] = ': عدد المشكلات'
VIEW_TERMS[': override the button name of the warning'] = ': تجاوز اسم زر التحذير'
VIEW_TERMS[': override the deadline of the warning'] = ': تجاوز الموعد النهائي للتحذير'
VIEW_TERMS[': override the description of the warning'] = ': تجاوز وصف التحذير'
VIEW_TERMS[': override the title of the warning'] = ': تجاوز عنوان التحذير'
VIEW_TERMS[': record on which the action is triggered'] = ': السجل الذي يُشغَّل عليه الإجراء'
VIEW_TERMS[': record on which the action is triggered; may be be void'] = ': السجل الذي يُشغَّل عليه الإجراء؛ قد يكون فارغًا'
VIEW_TERMS[': records containing the issue'] = ': السجلات التي تحتوي على المشكلة'
VIEW_TERMS[': recordset of all records on which the action is triggered in multi mode'] = ': مجموعة سجلات بكل السجلات التي يُشغَّل عليها الإجراء في الوضع المتعدد'
VIEW_TERMS[': recordset of all records on which the action is triggered in multi mode; may be void'] = ': مجموعة سجلات بكل السجلات التي يُشغَّل عليها الإجراء في الوضع المتعدد؛ قد تكون فارغة'
VIEW_TERMS[': string, name of the line, which defaults to the name field of the salary rule (useful if the name depends or should depend on something computed in the rule).'] = ': نص، اسم السطر، وافتراضيًا هو حقل اسم قاعدة الراتب (مفيد إذا كان الاسم يعتمد أو يجب أن يعتمد على شيء محسوب في القاعدة).'
VIEW_TERMS[': the current hr.payroll.warning object'] = ': كائن hr.payroll.warning الحالي'
VIEW_TERMS['To notify progress for CRON call and re-trigger a call if there is remaining tasks, use'] = 'للإبلاغ عن التقدم في نداء CRON وإعادة تشغيل النداء إذا بقيت مهام، استخدم'
VIEW_TERMS['To return a result to the AI agent, do'] = 'لإرجاع نتيجة إلى وكيل الذكاء الاصطناعي، نفّذ'
VIEW_TERMS['To return an action, assign:'] = 'لإرجاع إجراء، أسنِد:'
VIEW_TERMS['To login, use the following parameters (Python):'] = 'لتسجيل الدخول، استخدم المعاملات التالية (Python):'
VIEW_TERMS["To connect via MCP, add these details to your AI Assistant's settings:"] = 'للاتصال عبر MCP، أضف هذه التفاصيل إلى إعدادات مساعد الذكاء الاصطناعي لديك:'
VIEW_TERMS['Connect via RPC or MCP'] = 'الاتصال عبر RPC أو MCP'
VIEW_TERMS['Connect external services.'] = 'اربط الخدمات الخارجية.'
VIEW_TERMS['Here are some details about the connection:'] = 'إليك بعض التفاصيل عن الاتصال:'
VIEW_TERMS['is the Python code to compute the value of the field on a set of records. The value of the field must be assigned to each record with a dictionary-like assignment.'] = 'هو كود Python الذي يحسب قيمة الحقل على مجموعة من السجلات. يجب إسناد قيمة الحقل إلى كل سجل بإسناد يشبه القاموس.'
VIEW_TERMS['lists the fields that the current field depends on. It is a comma-separated list of field names, like'] = 'يسرد الحقول التي يعتمد عليها الحقل الحالي. وهو قائمة بأسماء حقول مفصولة بفواصل، مثل'
VIEW_TERMS['. You can also refer to fields accessible through other relational fields, for instance'] = '. يمكنك كذلك الإشارة إلى حقول يمكن الوصول إليها عبر حقول علائقية أخرى، مثل'
VIEW_TERMS['define how barcodes are recognized and categorized. When a barcode is scanned it is associated to the'] = 'تحدد كيف يُتعرَّف على الباركود ويُصنَّف. عند مسح باركود يُربط بـ'
VIEW_TERMS['rule with a matching pattern. The pattern syntax is that of regular expression, and a barcode is matched if the regular expression matches a prefix of the barcode.'] = 'القاعدة ذات النمط المطابق. صيغة النمط هي صيغة التعبير النمطي، ويُطابق الباركود إذا طابق التعبير النمطي بداية الباركود.'
VIEW_TERMS['Patterns can also define how numerical values, such as weight or price, can be encoded into the barcode. They are indicated by'] = 'يمكن للأنماط كذلك أن تحدد كيف تُرمَّز القيم الرقمية، كالوزن أو السعر، داخل الباركود. ويُشار إليها بـ'
VIEW_TERMS['. In these cases, the barcode field on the associated records'] = '. في هذه الحالات، حقل الباركود على السجلات المرتبطة'
VIEW_TERMS["where the N's define where the number's digits are encoded. Floats are also supported with the decimals indicated with D's, such as"] = 'حيث تحدد حروف N موضع ترميز أرقام العدد. والأعداد العشرية مدعومة أيضًا بالكسور المشار إليها بحروف D، مثل'
VIEW_TERMS['Print barcode commands and operation types'] = 'طباعة أوامر الباركود وأنواع العمليات'
VIEW_TERMS['Print barcode demo sheet'] = 'طباعة ورقة الباركود التجريبية'
VIEW_TERMS['Print storage locations'] = 'طباعة مواقع التخزين'
VIEW_TERMS['Barcodes Nomenclatures'] = 'تسميات الباركود'
VIEW_TERMS['Recommended for extra security.'] = 'موصى به لأمان إضافي.'
VIEW_TERMS['Secured by'] = 'مؤمَّن بواسطة'
VIEW_TERMS['Check if they are yours.'] = 'تحقّق من أنها لك.'
VIEW_TERMS['Update if compromised.'] = 'حدِّثها إذا تعرّضت للاختراق.'
VIEW_TERMS['Danger Zone'] = 'منطقة الخطر'
VIEW_TERMS['Use with caution'] = 'استخدمه بحذر'
VIEW_TERMS['This action cannot be undone.'] = 'لا يمكن التراجع عن هذا الإجراء.'
VIEW_TERMS['This change is irreversible'] = 'هذا التغيير لا رجعة فيه'
VIEW_TERMS['WARNING - This change is irreversible'] = 'تحذير - هذا التغيير لا رجعة فيه'
VIEW_TERMS['This operation will permanently erase all data currently stored by the modules!'] = 'ستؤدي هذه العملية إلى محو كل البيانات المخزّنة حاليًا بواسطة الوحدات نهائيًا!'
VIEW_TERMS['Disable your account, preventing any further login.'] = 'تعطيل حسابك، ومنع أي تسجيل دخول لاحق.'
VIEW_TERMS['Access rights associated with a group grant permissions. These are constrained by their domain and the restrictions.'] = 'حقوق الوصول المرتبطة بمجموعة تمنح أذونات. وهي مقيَّدة بنطاقها وبالقيود.'
VIEW_TERMS['Access rights without group apply global restrictions that cannot be bypassed.'] = 'حقوق الوصول بلا مجموعة تطبّق قيودًا عامة لا يمكن تجاوزها.'
VIEW_TERMS['Access rights documentation'] = 'دليل حقوق الوصول'
VIEW_TERMS['If a user belongs to several groups, the permissions are combined with a logical OR operator.'] = 'إذا كان المستخدم ينتمي إلى عدة مجموعات، تُجمع الأذونات بمعامل OR المنطقي.'
VIEW_TERMS['Permissions are combined together with a logical OR operator.'] = 'تُجمع الأذونات معًا بمعامل OR المنطقي.'
VIEW_TERMS['Restrictions are combined together with a logical AND operator.'] = 'تُجمع القيود معًا بمعامل AND المنطقي.'
VIEW_TERMS['Added groups:'] = 'المجموعات المضافة:'
VIEW_TERMS['Removed groups:'] = 'المجموعات المحذوفة:'
VIEW_TERMS['Trusted Device'] = 'جهاز موثوق'
VIEW_TERMS['Two-factor authentication enabled'] = 'المصادقة الثنائية مُفعَّلة'
VIEW_TERMS['Two-factor authentication not enabled'] = 'المصادقة الثنائية غير مُفعَّلة'
VIEW_TERMS['Check your Authenticator app for your code.'] = 'افتح تطبيق المصادقة للحصول على رمزك.'
VIEW_TERMS['Choose another method'] = 'اختر طريقة أخرى'
VIEW_TERMS['Use your passkey to authenticate'] = 'استخدم مفتاح المرور للمصادقة'
VIEW_TERMS["Let's first confirm it's you. Enter"] = 'لنتأكد أولًا من أنك أنت. أدخل'
VIEW_TERMS['Scan this QR Code with'] = 'امسح رمز QR هذا بواسطة'
VIEW_TERMS['Scan the QR code'] = 'امسح رمز QR'
VIEW_TERMS['Add identifier'] = 'إضافة معرّف'
VIEW_TERMS['Credential:'] = 'بيانات الاعتماد:'
VIEW_TERMS["This key won't be shown again. Please copy it and store it securely. Treat it like a password, it grants full access to your account."] = 'لن يُعرض هذا المفتاح مرة أخرى. انسخه واحفظه في مكان آمن. تعامل معه كأنه كلمة مرور، فهو يمنح وصولًا كاملًا إلى حسابك.'
VIEW_TERMS['A password reset was requested for the account linked to this email. You may change your password by following this link which will remain valid during'] = 'تم طلب إعادة تعيين كلمة المرور للحساب المرتبط بهذا البريد الإلكتروني. يمكنك تغيير كلمة المرور عبر هذا الرابط الذي يبقى صالحًا خلال'
VIEW_TERMS['If you do not expect this, you can safely ignore this email.'] = 'إذا لم تكن تتوقع ذلك، يمكنك تجاهل هذا البريد بأمان.'
VIEW_TERMS["If you don't recognize it, you should change your password immediately via this link:"] = 'إذا لم تتعرف عليه، فعليك تغيير كلمة المرور فورًا عبر هذا الرابط:'
VIEW_TERMS['IP Address:'] = 'عنوان IP:'
VIEW_TERMS['IP Addresses'] = 'عناوين IP'
VIEW_TERMS['Browser:'] = 'المتصفح:'
VIEW_TERMS['Platform:'] = 'النظام:'
VIEW_TERMS['Username:'] = 'اسم المستخدم:'
VIEW_TERMS['Server Name:'] = 'اسم الخادم:'
VIEW_TERMS['Server URL:'] = 'رابط الخادم:'
VIEW_TERMS['URI:'] = 'المسار:'
VIEW_TERMS['Authorizing...'] = 'جارٍ منح الصلاحية...'
VIEW_TERMS['The contact linked to this user is still active'] = 'جهة الاتصال المرتبطة بهذا المستخدم لا تزال نشطة'
VIEW_TERMS['Active User'] = 'مستخدم نشط'
VIEW_TERMS['Active Users'] = 'مستخدمون نشطون'
VIEW_TERMS['Go to my Account'] = 'الانتقال إلى حسابي'
VIEW_TERMS['Back to settings'] = 'رجوع إلى الإعدادات'
VIEW_TERMS['Back to the Homepage'] = 'رجوع إلى الصفحة الرئيسية'
VIEW_TERMS['Back to edit mode'] = 'رجوع إلى وضع التحرير'
VIEW_TERMS['Connect your Gmail account'] = 'اربط حساب Gmail الخاص بك'
VIEW_TERMS['Connect your Outlook account'] = 'اربط حساب Outlook الخاص بك'
VIEW_TERMS['Gmail Token Valid'] = 'رمز Gmail صالح'
VIEW_TERMS['Outlook Token Valid'] = 'رمز Outlook صالح'
VIEW_TERMS['Configure Alias Domain'] = 'إعداد نطاق الأسماء البديلة'
VIEW_TERMS['Setup your alias domain'] = 'أعدّ نطاق الأسماء البديلة'
VIEW_TERMS['Set Sender Name'] = 'تعيين اسم المُرسل'
VIEW_TERMS['Sent Emails'] = 'الرسائل المُرسلة'
VIEW_TERMS['You are no longer following the document:'] = 'لم تعد تتابع المستند:'
VIEW_TERMS['You have been successfully unsubscribed from:'] = 'تم إلغاء اشتراكك بنجاح من:'
VIEW_TERMS["You'll now receive updates for the following"] = 'ستصلك الآن التحديثات لما يلي'
VIEW_TERMS["You'll now receive updates for this"] = 'ستصلك الآن التحديثات لهذا'
VIEW_TERMS['They added the following comment:'] = 'أضافوا التعليق التالي:'
VIEW_TERMS['Hi,'] = 'مرحبًا،'
VIEW_TERMS['Warn me'] = 'نبّهني'
VIEW_TERMS['Warning:'] = 'تحذير:'
VIEW_TERMS['Errors marked with'] = 'الأخطاء المعلّمة بـ'
VIEW_TERMS['One or more error(s) occurred during file generation:'] = 'حدث خطأ أو أكثر أثناء توليد الملف:'
VIEW_TERMS['Please try again later.'] = 'يُرجى المحاولة لاحقًا.'
VIEW_TERMS["Don't panic."] = 'لا تقلق.'
VIEW_TERMS['Maybe you were looking for one of these'] = 'ربما كنت تبحث عن أحد هذه'
VIEW_TERMS['Try the following'] = 'جرّب ما يلي'
VIEW_TERMS['Below this list, try'] = 'أسفل هذه القائمة، جرّب'
VIEW_TERMS['Consider also'] = 'انظر كذلك'
VIEW_TERMS["If you think it's our mistake, please send us a message on"] = 'إذا كنت تعتقد أن الخطأ من جانبنا، أرسل لنا رسالة على'
VIEW_TERMS['An error occurred with your account. Please contact the support for more information...'] = 'حدث خطأ في حسابك. يُرجى التواصل مع الدعم لمزيد من المعلومات...'
VIEW_TERMS['Video conference'] = 'اجتماع مرئي'
VIEW_TERMS['Manage my calendars'] = 'إدارة تقويماتي'
VIEW_TERMS['Pick a date and time'] = 'اختر تاريخًا ووقتًا'
VIEW_TERMS['Are you sure you want to archive these events ?'] = 'هل تريد بالتأكيد أرشفة هذه الأحداث؟'
VIEW_TERMS['Are you sure you want to archive this event ?'] = 'هل تريد بالتأكيد أرشفة هذا الحدث؟'
VIEW_TERMS['Are you sure you want to delete these events ?'] = 'هل تريد بالتأكيد حذف هذه الأحداث؟'
VIEW_TERMS['Are you sure you want to delete this event ?'] = 'هل تريد بالتأكيد حذف هذا الحدث؟'
VIEW_TERMS['Some events containing recurrence are selected, only this occurrence will be archived.'] = 'بعض الأحداث المحددة متكررة، وستُؤرشف هذه المناسبة فقط.'
VIEW_TERMS['Some events containing recurrence are selected, only this occurrence will be unlinked.'] = 'بعض الأحداث المحددة متكررة، وسيُفصل ارتباط هذه المناسبة فقط.'
VIEW_TERMS['Notify attendees of confirmed events that the event was canceled?'] = 'هل تُبلِغ حاضري الأحداث المؤكدة بأن الحدث أُلغي؟'
VIEW_TERMS['The following attendees do not have an email address set. They will not be invited to the event.'] = 'الحاضرون التالون ليس لديهم بريد إلكتروني محدد. لن تُرسل إليهم دعوة للحدث.'
VIEW_TERMS['Not available at the selected time:'] = 'غير متاح في الوقت المحدد:'
VIEW_TERMS['Repeat on'] = 'التكرار في'
VIEW_TERMS['Ensure you follow the correct format and order. For example: Send invitations #event @Mitchell !'] = 'تأكد من اتباع الصيغة والترتيب الصحيحين. مثال: إرسال الدعوات #event @Mitchell !'
VIEW_TERMS['Welcome to the To-do app!'] = 'مرحبًا بك في تطبيق المهام!'
VIEW_TERMS['This private to-do is for you to play around with.'] = 'هذه مهمة خاصة بك لتجربة التطبيق.'
VIEW_TERMS['Click anywhere, and just start typing'] = 'انقر في أي مكان وابدأ الكتابة'
VIEW_TERMS['Use it to manage your work, take notes on the go, and create tasks based on them.'] = 'استخدمه لإدارة عملك وتسجيل الملاحظات أثناء التنقل وإنشاء مهام منها.'
VIEW_TERMS['Use these keywords in the title to streamline your to-dos:'] = 'استخدم هذه الكلمات المفتاحية في العنوان لتنظيم مهامك:'
VIEW_TERMS['Add tags to categorize the to-do'] = 'أضف وسومًا لتصنيف المهمة'
VIEW_TERMS['Assign the to-do to a specific user'] = 'أسنِد المهمة إلى مستخدم محدد'
VIEW_TERMS['Mark the to-do as high priority'] = 'علّم المهمة بأولوية عالية'
VIEW_TERMS['Mark the to-do as medium priority'] = 'علّم المهمة بأولوية متوسطة'
VIEW_TERMS['Mark the to-do as urgent'] = 'علّم المهمة كعاجلة'
VIEW_TERMS["Check this box to indicate it's done"] = 'حدّد هذا المربع للإشارة إلى إنجازها'
VIEW_TERMS['Add a checklist (/'] = 'أضف قائمة تحقق (/'
VIEW_TERMS['Add a separator (/'] = 'أضف فاصلًا (/'
VIEW_TERMS['Use /'] = 'استخدم /'
VIEW_TERMS['Select text to'] = 'حدّد النص لـ'
VIEW_TERMS['Press Ctrl+Z/⌘+Z to undo any change'] = 'اضغط Ctrl+Z/⌘+Z للتراجع عن أي تغيير'
VIEW_TERMS['By default, to-dos are only visible to you. You can share them with other users by adding them as'] = 'المهام مرئية لك فقط افتراضيًا. يمكنك مشاركتها مع مستخدمين آخرين بإضافتهم كـ'
VIEW_TERMS['This action will make it visible to other users.'] = 'سيجعلها هذا الإجراء مرئية للمستخدمين الآخرين.'
VIEW_TERMS['If you want to assign your to-do to a specific project, open the ⚙️ menu and click'] = 'إذا أردت إسناد مهمتك إلى مشروع محدد، افتح قائمة ⚙️ وانقر'
VIEW_TERMS['Access your personal pipeline with your to-dos and assigned tasks by going to the Project app and clicking'] = 'اطّلع على مسارك الشخصي بمهامك والمهام المسندة إليك من تطبيق المشاريع بالنقر على'
VIEW_TERMS['There, your to-dos are listed as'] = 'هناك تُدرج مهامك باعتبارها'
VIEW_TERMS['Any task you create privately will also be included in your to-dos. Essentially, they are interchangeable.'] = 'أي مهمة تنشئها بشكل خاص ستُدرج كذلك في مهامك. فهما في الجوهر شيء واحد.'
VIEW_TERMS['Customize the stages from the'] = 'خصّص المراحل من'
VIEW_TERMS['Ready to give it a spin?'] = 'هل أنت مستعد للتجربة؟'
VIEW_TERMS['Check it out'] = 'جرّبه'
VIEW_TERMS['Keep the'] = 'أبقِ'
VIEW_TERMS['Other features are accessible through'] = 'الميزات الأخرى متاحة عبر'
VIEW_TERMS['Grouping by'] = 'التجميع حسب'
VIEW_TERMS['Want to add your own KPIs?'] = 'تريد إضافة مؤشرات الأداء الخاصة بك؟'
VIEW_TERMS['Want to speed up operations?'] = 'تريد تسريع العمليات؟'
VIEW_TERMS['Run your business from anywhere with'] = 'أدِر عملك من أي مكان مع'
VIEW_TERMS['Current balance'] = 'الرصيد الحالي'
VIEW_TERMS['on this account:'] = 'على هذا الحساب:'
VIEW_TERMS['% on'] = '% على'
VIEW_TERMS['% Hourly Rate'] = '% من الأجر بالساعة'
VIEW_TERMS['% if paid within'] = '% إذا تم الدفع خلال'
VIEW_TERMS['(CR)'] = '(دائن)'
VIEW_TERMS['(DR)'] = '(مدين)'
VIEW_TERMS['(end of year balances)'] = '(أرصدة نهاية السنة)'
VIEW_TERMS['(for full history)'] = '(للسجل الكامل)'
VIEW_TERMS['Disc.'] = 'خصم'
VIEW_TERMS['Down payment'] = 'دفعة مقدمة'
VIEW_TERMS['Full amount'] = 'المبلغ الكامل'
VIEW_TERMS['Installment'] = 'قسط'
VIEW_TERMS['Open Items'] = 'البنود المفتوحة'
VIEW_TERMS['Reconciled Items'] = 'البنود المسوّاة'
VIEW_TERMS['Reconciliation'] = 'التسوية'
VIEW_TERMS['Secure entries up to'] = 'تأمين القيود حتى'
VIEW_TERMS['Lock transactions up to specific dates, inclusive'] = 'قفل الحركات حتى تواريخ محددة، شاملة'
VIEW_TERMS['Changed Lock Date:'] = 'تاريخ القفل المعدَّل:'
VIEW_TERMS['Credit Note Date'] = 'تاريخ إشعار الدائن'
VIEW_TERMS['Invoice Date:'] = 'تاريخ الفاتورة:'
VIEW_TERMS['Entry Date:'] = 'تاريخ القيد:'
VIEW_TERMS['Amount Due:'] = 'المبلغ المستحق:'
VIEW_TERMS['Amount In Currency'] = 'المبلغ بالعملة'
VIEW_TERMS['Total amount in words:'] = 'المبلغ الإجمالي كتابة:'
VIEW_TERMS['Taxable Supply'] = 'توريد خاضع للضريبة'
VIEW_TERMS['Fiscal Position Remark:'] = 'ملاحظة الوضع الضريبي:'
VIEW_TERMS['Payment Terms:'] = 'شروط الدفع:'
VIEW_TERMS['Communication:'] = 'البيان:'
VIEW_TERMS['Paid by:'] = 'دفعها:'
VIEW_TERMS['Invoiced:'] = 'المفوتر:'
VIEW_TERMS['Invoices:'] = 'الفواتير:'
VIEW_TERMS['Pending Invoices'] = 'الفواتير المعلّقة'
VIEW_TERMS['An accrual entry of'] = 'قيد استحقاق بمقدار'
VIEW_TERMS['This entry has been generated through the Invoicing app, before installing Accounting. Its balance has been imported separately.'] = 'أُنشئ هذا القيد من تطبيق الفوترة قبل تثبيت المحاسبة. وقد استُورد رصيده على حدة.'
VIEW_TERMS['Choose a journal and a starting date. The system will try to automatically reconcile all unreconciled bank transactions from that date until today.'] = 'اختر دفترًا وتاريخ بداية. سيحاول النظام تسوية كل الحركات البنكية غير المسوّاة تلقائيًا من ذلك التاريخ إلى اليوم.'
VIEW_TERMS['The Bank Account could be a duplicate of'] = 'قد يكون الحساب البنكي نسخة مكررة من'
VIEW_TERMS['This document might be a duplicate of'] = 'قد يكون هذا المستند نسخة مكررة من'
VIEW_TERMS['This payment has the same partner, amount and date as'] = 'هذه الدفعة لها نفس الشريك والمبلغ والتاريخ مثل'
VIEW_TERMS['Warning: this order might be a duplicate of'] = 'تحذير: قد يكون هذا الأمر نسخة مكررة من'
VIEW_TERMS['Delete all duplicates'] = 'حذف كل المكررات'
VIEW_TERMS['Delete duplicate'] = 'حذف المكرر'
VIEW_TERMS['Delete Selected'] = 'حذف المحدد'
VIEW_TERMS['The currency is missing or incorrect.'] = 'العملة مفقودة أو غير صحيحة.'
VIEW_TERMS['The expenses will already be reimbursed in a payslip. Make sure this payment is intended.'] = 'سيتم رد النفقات بالفعل في قسيمة راتب. تأكد من أن هذه الدفعة مقصودة.'
VIEW_TERMS["This bill was already paid by an employee and the bill has been sent to you. Don't pay the supplier"] = 'دفع موظف هذه الفاتورة بالفعل وأُرسلت إليك. لا تدفع للمورّد'
VIEW_TERMS["Service's Bill"] = 'فاتورة الخدمة'
VIEW_TERMS['Waiting for Bill'] = 'في انتظار الفاتورة'
VIEW_TERMS['Waiting for Payment'] = 'في انتظار الدفع'
VIEW_TERMS['Waiting Payment'] = 'في انتظار الدفع'
VIEW_TERMS['Processing Payment'] = 'جارٍ معالجة الدفع'
VIEW_TERMS['Save my payment details'] = 'حفظ بيانات الدفع الخاصة بي'
VIEW_TERMS['Saved Payment Methods'] = 'طرق الدفع المحفوظة'
VIEW_TERMS['No payment methods are available'] = 'لا توجد طرق دفع متاحة'
VIEW_TERMS['No payment providers are configured'] = 'لم تُعدّ أي مزوّدات دفع'
VIEW_TERMS['You must be logged in to pay.'] = 'يجب تسجيل الدخول للدفع.'
VIEW_TERMS['Make sure you are logged in as the correct partner before making this payment.'] = 'تأكد من تسجيل دخولك بالشريك الصحيح قبل إتمام هذه الدفعة.'
VIEW_TERMS['There was an error processing your payment: transaction failed.'] = 'حدث خطأ أثناء معالجة دفعتك: فشلت العملية.'
VIEW_TERMS['There is a partial capture pending. Please wait a moment for it to be processed. Check your payment provider configuration if the capture is still pending after a few minutes.'] = 'هناك تحصيل جزئي معلّق. انتظر قليلًا حتى تُعالج العملية. تحقّق من إعداد مزوّد الدفع إذا بقي التحصيل معلّقًا بعد دقائق.'
VIEW_TERMS['There is a refund pending for this payment. Wait a moment for it to be processed. If the refund is still pending in a few minutes, please check your payment provider configuration.'] = 'هناك استرداد معلّق لهذه الدفعة. انتظر قليلًا حتى تُعالج العملية. إذا بقي الاسترداد معلّقًا بعد دقائق، تحقّق من إعداد مزوّد الدفع.'
VIEW_TERMS['You can not capture a negative amount nor more than'] = 'لا يمكنك تحصيل مبلغ سالب ولا أكثر من'
VIEW_TERMS['These properties are set to match the behavior of providers and that of their integration with Odoo regarding this payment method. Any change may result in errors and should be tested on a test database first.'] = 'ضُبطت هذه الخصائص لتوافق سلوك المزوّدات وتكاملها مع Odoo بشأن طريقة الدفع هذه. وأي تغيير قد يسبب أخطاء وينبغي اختباره على قاعدة بيانات تجريبية أولًا.'
VIEW_TERMS['Creating a payment provider from scratch is not supported; please use the'] = 'إنشاء مزوّد دفع من الصفر غير مدعوم؛ يُرجى استخدام'
VIEW_TERMS['By paying a'] = 'بدفع'
VIEW_TERMS['Never miss a deadline, with automated statements and alerts.'] = 'لا يفوتك موعد نهائي، مع كشوف وتنبيهات تلقائية.'
VIEW_TERMS['You can choose how you want us to send your invoices, and with which electronic format.'] = 'يمكنك اختيار الطريقة التي نرسل بها فواتيرك، وبأي صيغة إلكترونية.'
VIEW_TERMS['Your email has been discarded. the e-mail address you have used only accepts new invoices:'] = 'تم تجاهل بريدك. العنوان الذي استخدمته لا يقبل إلا الفواتير الجديدة:'
VIEW_TERMS['This file was generated using the universal'] = 'أُنشئ هذا الملف باستخدام'
VIEW_TERMS['It is not an official document.'] = 'وهو ليس مستندًا رسميًا.'
VIEW_TERMS['Next Transfer'] = 'التحويل القادم'
VIEW_TERMS['Full Chart'] = 'الشجرة الكاملة'
VIEW_TERMS['Shipping address'] = 'عنوان الشحن'
VIEW_TERMS['Shipping Address'] = 'عنوان الشحن'
VIEW_TERMS['Shipping address:'] = 'عنوان الشحن:'
VIEW_TERMS['Shipping Date'] = 'تاريخ الشحن'
VIEW_TERMS['Shipped'] = 'تم الشحن'
VIEW_TERMS['Delivery Address:'] = 'عنوان التوصيل:'
VIEW_TERMS['Customer Address:'] = 'عنوان العميل:'
VIEW_TERMS['Recipient address'] = 'عنوان المستلم'
VIEW_TERMS['Invoicing and Shipping Address'] = 'عنوان الفوترة والشحن'
VIEW_TERMS['Warehouse Address'] = 'عنوان المستودع'
VIEW_TERMS['Address block'] = 'كتلة العنوان'
VIEW_TERMS['Company address block'] = 'كتلة عنوان الشركة'
VIEW_TERMS['Company details block'] = 'كتلة بيانات الشركة'
VIEW_TERMS['Information block'] = 'كتلة المعلومات'
VIEW_TERMS['Header:'] = 'الترويسة:'
VIEW_TERMS['Your Contact'] = 'جهة الاتصال الخاصة بك'
VIEW_TERMS['Your Order Reference'] = 'مرجع أمرك'
VIEW_TERMS['Your Reference'] = 'مرجعك'
VIEW_TERMS['Your advantage'] = 'ميزتك'
VIEW_TERMS['Sales Order #'] = 'أمر البيع رقم'
VIEW_TERMS['Sales Order:'] = 'أمر البيع:'
VIEW_TERMS['Order:'] = 'الأمر:'
VIEW_TERMS['Order Date:'] = 'تاريخ الأمر:'
VIEW_TERMS['Order Again'] = 'إعادة الطلب'
VIEW_TERMS['Order Deadline:'] = 'الموعد النهائي للأمر:'
VIEW_TERMS['Confirmation Date:'] = 'تاريخ التأكيد:'
VIEW_TERMS['Request For Quotation Date:'] = 'تاريخ طلب عرض السعر:'
VIEW_TERMS['Contact us to get a new quotation.'] = 'تواصل معنا للحصول على عرض سعر جديد.'
VIEW_TERMS['This offer expired!'] = 'انتهت صلاحية هذا العرض!'
VIEW_TERMS['This quotation has been cancelled.'] = 'أُلغي عرض السعر هذا.'
VIEW_TERMS['Warning: This quote\xa0contains archived product(s)'] = 'تحذير: يحتوي عرض السعر هذا على منتج (منتجات) مؤرشفة'
VIEW_TERMS['Price Comparison'] = 'مقارنة الأسعار'
VIEW_TERMS['Estimated revenue'] = 'الإيراد المقدَّر'
VIEW_TERMS['Expected Revenues:'] = 'الإيرادات المتوقعة:'
VIEW_TERMS['All sales teams will use this setting by default.'] = 'ستستخدم كل فرق البيع هذا الإعداد افتراضيًا.'
VIEW_TERMS['Periodically assign leads based on priorities and filters.'] = 'إسناد العملاء المحتملين دوريًا حسب الأولويات والمرشحات.'
VIEW_TERMS['Similar Lead'] = 'عميل محتمل مشابه'
VIEW_TERMS['Similar Leads'] = 'عملاء محتملون مشابهون'
VIEW_TERMS['Merged the Lead/Opportunity'] = 'تم دمج العميل المحتمل/الفرصة'
VIEW_TERMS['Convert the selected Leads to Opportunities and merge all duplicates listed below.'] = 'تحويل العملاء المحتملين المحددين إلى فرص ودمج كل المكررات المدرجة أدناه.'
VIEW_TERMS['Potential duplicates found. Use "Convert &amp; Merge with duplicates" to clean your data before converting.'] = 'تم العثور على مكررات محتملة. استخدم "تحويل ودمج مع المكررات" لتنظيف بياناتك قبل التحويل.'
VIEW_TERMS['Enrichment could not be done because the email address does not look valid.'] = 'لم يتعذّر الإثراء لأن البريد الإلكتروني لا يبدو صالحًا.'
VIEW_TERMS['No company data found based on the email address or email address is one of an email provider. No credit was consumed.'] = 'لم تُوجد بيانات شركة من البريد الإلكتروني، أو أن البريد يعود إلى مزوّد بريد. لم يُستهلك أي رصيد.'
VIEW_TERMS['Your request did not return any result (no credits were used). Try removing some filters.'] = 'لم يُرجع طلبك أي نتيجة (لم تُستخدم أرصدة). جرّب إزالة بعض المرشحات.'
VIEW_TERMS['Founded'] = 'سنة التأسيس'
VIEW_TERMS['Sectors'] = 'القطاعات'
VIEW_TERMS['Technologies Used'] = 'التقنيات المستخدمة'
VIEW_TERMS['Last Rating'] = 'آخر تقييم'
VIEW_TERMS['Customer View'] = 'عرض العميل'
VIEW_TERMS['Customer Code'] = 'رمز العميل'
VIEW_TERMS['Register Name:'] = 'اسم السجل:'
VIEW_TERMS['Document type:'] = 'نوع المستند:'
VIEW_TERMS['Templates:'] = 'القوالب:'
VIEW_TERMS['Instructions:'] = 'التعليمات:'
VIEW_TERMS['Reports:'] = 'التقارير:'
VIEW_TERMS['Results:'] = 'النتائج:'
VIEW_TERMS['Output:'] = 'الناتج:'
VIEW_TERMS['Menu:'] = 'القائمة:'
VIEW_TERMS['View:'] = 'العرض:'
VIEW_TERMS['Operator:'] = 'المعامل:'
VIEW_TERMS['Dependencies:'] = 'التبعيات:'
VIEW_TERMS['Computed On:'] = 'يُحسب على:'
VIEW_TERMS['Children:'] = 'الأبناء:'
VIEW_TERMS['Context Action'] = 'إجراء السياق'
VIEW_TERMS['Display On'] = 'يظهر في'
VIEW_TERMS['Button Color'] = 'لون الزر'
VIEW_TERMS['Filter By:'] = 'التصفية حسب:'
VIEW_TERMS['Group By:'] = 'التجميع حسب:'
VIEW_TERMS['Sort By:'] = 'الترتيب حسب:'
VIEW_TERMS['Show all'] = 'إظهار الكل'
VIEW_TERMS['Edit information'] = 'تعديل المعلومات'
VIEW_TERMS['Download / Print'] = 'تنزيل / طباعة'
VIEW_TERMS['Please confirm that you want to'] = 'يُرجى تأكيد أنك تريد'
VIEW_TERMS['Open Parent Document'] = 'فتح المستند الأصل'
VIEW_TERMS['➔ Open Report'] = '➔ فتح التقرير'
VIEW_TERMS['Based on variants'] = 'حسب المتغيرات'
VIEW_TERMS['Allocate'] = 'تخصيص'
VIEW_TERMS['Take'] = 'أخذ'
VIEW_TERMS['Make Billable'] = 'جعله قابلًا للفوترة'
VIEW_TERMS['Burndown'] = 'منحنى الإنجاز'
VIEW_TERMS['Kanban view'] = 'عرض كانبان'
VIEW_TERMS['Inherited'] = 'موروث'
VIEW_TERMS['Awaiting arrival'] = 'في انتظار الوصول'
VIEW_TERMS['Expected Arrival:'] = 'الوصول المتوقع:'
VIEW_TERMS['Expected delivery:'] = 'التوصيل المتوقع:'
VIEW_TERMS['Requested Ship Date:'] = 'تاريخ الشحن المطلوب:'
VIEW_TERMS['Scheduled Date:'] = 'التاريخ المجدول:'
VIEW_TERMS['Planned Date:'] = 'التاريخ المخطط:'
VIEW_TERMS['Done Date:'] = 'تاريخ الإنجاز:'
VIEW_TERMS['Receipt Date:'] = 'تاريخ الاستلام:'
VIEW_TERMS['Departure Date:'] = 'تاريخ المغادرة:'
VIEW_TERMS['Due Date:'] = 'تاريخ الاستحقاق:'
VIEW_TERMS['Demand:'] = 'المطلوب:'
VIEW_TERMS['In:'] = 'داخل:'
VIEW_TERMS['Out:'] = 'خارج:'
VIEW_TERMS['Min:'] = 'الحد الأدنى:'
VIEW_TERMS['Max:'] = 'الحد الأعلى:'
VIEW_TERMS['Min qty:'] = 'الكمية الدنيا:'
VIEW_TERMS['Max qty:'] = 'الكمية العليا:'
VIEW_TERMS['Current Inventory:'] = 'المخزون الحالي:'
VIEW_TERMS['Incoterm:'] = 'شرط التسليم الدولي:'
VIEW_TERMS['Responsible:'] = 'المسؤول:'
VIEW_TERMS['Manager:'] = 'المدير:'
VIEW_TERMS['Equipment:'] = 'المعدة:'
VIEW_TERMS['Equipments'] = 'المعدات'
VIEW_TERMS['Maintenance:'] = 'الصيانة:'
VIEW_TERMS['Milestone:'] = 'المعلم:'
VIEW_TERMS['Daily Cost:'] = 'التكلفة اليومية:'
VIEW_TERMS['Time Remaining:'] = 'الوقت المتبقي:'
VIEW_TERMS['Remaining quantities not yet delivered:'] = 'الكميات المتبقية التي لم تُسلَّم بعد:'
VIEW_TERMS['Move forward expected delivery dates by'] = 'تقديم تواريخ التوصيل المتوقعة بمقدار'
VIEW_TERMS['Replenish Quantities'] = 'تجديد الكميات'
VIEW_TERMS['When forecasted inventory reaches the minimum, replenish to reach maximum.'] = 'عندما يبلغ المخزون المتوقع الحد الأدنى، جدّد التوريد للوصول إلى الحد الأعلى.'
VIEW_TERMS['Where do you want to send the products?'] = 'إلى أين تريد إرسال المنتجات؟'
VIEW_TERMS['Show availability report'] = 'إظهار تقرير التوفر'
VIEW_TERMS['All products could not be reserved. Click on the "Reserve" button to try to reserve products.'] = 'لم يتسنَّ حجز كل المنتجات. انقر زر "حجز" لمحاولة حجز المنتجات.'
VIEW_TERMS['No assigned package'] = 'لا توجد عبوة مسندة'
VIEW_TERMS['Products with no package assigned'] = 'منتجات بلا عبوة مسندة'
VIEW_TERMS['Scannable Package Contents'] = 'محتويات العبوة القابلة للمسح'
VIEW_TERMS['Returned products'] = 'المنتجات المرتجعة'
VIEW_TERMS['Return reason'] = 'سبب الإرجاع'
VIEW_TERMS['Please put this document inside your return parcel.'] = 'يُرجى وضع هذا المستند داخل شحنة الإرجاع.'
VIEW_TERMS['The done move line has been corrected.'] = 'تم تصحيح سطر الحركة المنجَز.'
VIEW_TERMS['The initial demand has been updated.'] = 'تم تحديث الطلب الأولي.'
VIEW_TERMS['The received quantity has been updated.'] = 'تم تحديث الكمية المستلمة.'
VIEW_TERMS['Due to some stock moves done between your initial update of the quantity and now, the difference of quantity is not consistent anymore.'] = 'بسبب حركات مخزون نُفِّذت بين تحديثك الأولي للكمية والآن، لم يبق فرق الكمية متسقًا.'
VIEW_TERMS['(the Counted Quantity will be updated to reflect the same difference as when you counted)'] = '(ستُحدَّث الكمية المعدودة لتعكس الفرق نفسه الذي كان عند العد)'
VIEW_TERMS['(the Difference will be updated)'] = '(سيُحدَّث الفرق)'
VIEW_TERMS['Set Deficit to'] = 'تعيين النقص إلى'
VIEW_TERMS['Set Excess to'] = 'تعيين الزيادة إلى'
VIEW_TERMS['You are about to confirm this Delivery Order by SMS Text Message.'] = 'أنت على وشك تأكيد أمر التوصيل هذا برسالة نصية قصيرة.'
VIEW_TERMS['This feature can easily be disabled from the Settings of Inventory or by clicking on "Disable SMS".'] = 'يمكن تعطيل هذه الميزة بسهولة من إعدادات المخزون أو بالنقر على "تعطيل الرسائل النصية".'
VIEW_TERMS['You cannot send SMS while your account is not registered.'] = 'لا يمكنك إرسال رسائل نصية ما لم يكن حسابك مسجّلًا.'
VIEW_TERMS['Invalid number:'] = 'رقم غير صالح:'
VIEW_TERMS['Send an alert'] = 'إرسال تنبيه'
VIEW_TERMS['Departments and Employees'] = 'الأقسام والموظفون'
VIEW_TERMS['Contract Type:'] = 'نوع العقد:'
VIEW_TERMS['Marital Status:'] = 'الحالة الاجتماعية:'
VIEW_TERMS['Working Schedule:'] = 'جدول العمل:'
VIEW_TERMS['Work Days'] = 'أيام العمل'
VIEW_TERMS['Total (Days)'] = 'الإجمالي (أيام)'
VIEW_TERMS['Total Days:'] = 'إجمالي الأيام:'
VIEW_TERMS['Total Hours:'] = 'إجمالي الساعات:'
VIEW_TERMS['Cancel Departure'] = 'إلغاء المغادرة'
VIEW_TERMS['Define how this time type affects payslips and salary computation.'] = 'حدّد كيف يؤثر نوع الوقت هذا في قسائم الرواتب وحساب الراتب.'
VIEW_TERMS['Configure how time off requests are approved, allocated and managed for this time type.'] = 'حدّد كيف تُعتمد طلبات الإجازة وتُخصَّص وتُدار لنوع الوقت هذا.'
VIEW_TERMS['Resetting this Time Type will remove any manual changes made to its setup and update it to the latest standard configuration available in the current version of the database. This action will also resume automatic updates for the rule moving forward.'] = 'سيؤدي إعادة تعيين نوع الوقت هذا إلى إزالة أي تغييرات يدوية على إعداده وتحديثه إلى أحدث إعداد قياسي متاح في النسخة الحالية من قاعدة البيانات. وسيستأنف هذا الإجراء كذلك التحديثات التلقائية للقاعدة مستقبلًا.'
VIEW_TERMS['Resetting this rule will remove any manual changes made to its setup and update it to the latest standard configuration available in the current version of the database. This action will also resume automatic updates for the rule moving forward.'] = 'سيؤدي إعادة تعيين هذه القاعدة إلى إزالة أي تغييرات يدوية على إعدادها وتحديثها إلى أحدث إعداد قياسي متاح في النسخة الحالية من قاعدة البيانات. وسيستأنف هذا الإجراء كذلك التحديثات التلقائية للقاعدة مستقبلًا.'
VIEW_TERMS['The allocated days cannot be used, because the allocation is set to finish in the past.'] = 'لا يمكن استخدام الأيام المخصصة، لأن التخصيص مضبوط على الانتهاء في الماضي.'
VIEW_TERMS['Select to which recipient the email alert will be sent to. For: - Assistant: Email will be sent to Payroll Assistants, Officers and Administrators - Officers: Email will be sent to Payroll Officers and Administrators'] = 'اختر المستلم الذي يُرسل إليه تنبيه البريد. فإذا كان: - مساعد: يُرسل البريد إلى مساعدي الرواتب ومسؤوليها ومديريها - مسؤول: يُرسل البريد إلى مسؤولي الرواتب ومديريها'
VIEW_TERMS['Draft PDFs will be generated for all payslips and attached in their chatter. Are you sure you want to proceed?'] = 'ستُنشأ ملفات PDF مسودة لكل قسائم الرواتب وتُرفق في محادثاتها. هل تريد بالتأكيد المتابعة؟'
VIEW_TERMS['No payrun id passed in context.'] = 'لم يُمرَّر معرّف دورة رواتب في السياق.'
VIEW_TERMS['(Caps can affect that gain)'] = '(قد تؤثر الحدود العليا في ذلك العائد)'
VIEW_TERMS['Are you sure you want to delete these employees?'] = 'هل تريد بالتأكيد حذف هؤلاء الموظفين؟'
VIEW_TERMS['Uh-oh! The employee you’re trying to delete still has some timesheets hanging around and can’t be deleted.'] = 'عذرًا! الموظف الذي تحاول حذفه لا تزال لديه سجلات دوام، ولا يمكن حذفه.'
VIEW_TERMS['So here are your two options: either delete those timesheets or consider archiving the employee instead.'] = 'فأمامك خياران: إما حذف سجلات الدوام تلك أو أرشفة الموظف بدلًا من حذفه.'
VIEW_TERMS['You cannot log timesheets on this project since it is linked to an inactive analytic account.'] = 'لا يمكنك تسجيل الدوام على هذا المشروع لأنه مرتبط بحساب تحليلي غير نشط.'
VIEW_TERMS['Please change this account, or reactivate the current one to timesheet on the project.'] = 'يُرجى تغيير هذا الحساب أو إعادة تنشيط الحساب الحالي لتسجيل الدوام على المشروع.'
VIEW_TERMS['Please switch to another account, or reactivate the current one to timesheet on the project.'] = 'يُرجى التحويل إلى حساب آخر أو إعادة تنشيط الحساب الحالي لتسجيل الدوام على المشروع.'
VIEW_TERMS['Time recorded on sub-tasks:'] = 'الوقت المسجَّل على المهام الفرعية:'
VIEW_TERMS['Timesheets without a sales order item are reported as'] = 'تُدرج سجلات الدوام بلا بند أمر بيع باعتبارها'
VIEW_TERMS["Define the rate at which an employee's time is billed based on their expertise, skills, or experience. To bill the same service at a different rate, create separate sales order items."] = 'حدّد السعر الذي يُفوتر به وقت الموظف حسب تخصصه أو مهاراته أو خبرته. ولفوترة الخدمة نفسها بسعر مختلف، أنشئ بنود أمر بيع منفصلة.'
VIEW_TERMS['Be aware that editing the architecture of a standard view is not advised, since the changes will be overwritten during future module updates.'] = 'انتبه إلى أن تعديل بنية عرض قياسي غير مستحسن، لأن التغييرات ستُستبدل عند تحديثات الوحدات المستقبلية.'
VIEW_TERMS['We recommend applying modifications to standard views through inherited views or customization with Odoo Studio.'] = 'نوصي بتطبيق التعديلات على العروض القياسية عبر عروض موروثة أو بالتخصيص بواسطة Odoo Studio.'
VIEW_TERMS['This is a visual representation of the xml content.'] = 'هذا تمثيل مرئي لمحتوى XML.'
VIEW_TERMS['This view has no previous version.'] = 'لا توجد نسخة سابقة لهذا العرض.'
VIEW_TERMS['This view is not coming from a file.'] = 'هذا العرض لا يأتي من ملف.'
VIEW_TERMS['You need two views to compare.'] = 'تحتاج إلى عرضين للمقارنة.'
VIEW_TERMS['No diff available'] = 'لا تتوفر مقارنة'
VIEW_TERMS['Please note that your view includes invalid locators.'] = 'يُرجى ملاحظة أن عرضك يتضمن محدّدات غير صالحة.'
VIEW_TERMS['These nodes could not be anchored to the parent view and have no effect.'] = 'لم يتسنَّ تثبيت هذه العُقد في العرض الأصل، ولا أثر لها.'
VIEW_TERMS['For your reference, invalid xpath nodes are highlighted in red.'] = 'للعلم، عُقد xpath غير الصالحة مميزة بالأحمر.'
VIEW_TERMS['This issue may have arisen as a result of manual modifications or during the upgrade process.'] = 'قد تكون هذه المشكلة نتجت عن تعديلات يدوية أو خلال عملية الترقية.'
VIEW_TERMS['The selected modules have been updated/installed!'] = 'تم تحديث/تثبيت الوحدات المحددة!'
VIEW_TERMS['We suggest to reload the menu tab to see the new menus (Ctrl+T then Ctrl+R)."'] = 'نقترح إعادة تحميل تبويب القوائم لرؤية القوائم الجديدة (Ctrl+T ثم Ctrl+R)."'
VIEW_TERMS['Click on Update below to start the process...'] = 'انقر على تحديث أدناه لبدء العملية...'
VIEW_TERMS['Activate and Translate'] = 'التنشيط والترجمة'
VIEW_TERMS['This is a preview of your Terms &amp; Conditions.'] = 'هذه معاينة لأحكامك وشروطك.'
VIEW_TERMS['Temporal mode will merge all samples.'] = 'سيدمج الوضع الزمني كل العينات.'
VIEW_TERMS['It can lead to partially invalid result in case of concurrent profiles.'] = 'وقد يؤدي إلى نتيجة غير صالحة جزئيًا في حالة وجود ملفات تعريف متزامنة.'
VIEW_TERMS['Create Unsplash Account'] = 'إنشاء حساب Unsplash'
VIEW_TERMS['Some images may not be royalty-free and should not be published online.'] = 'قد لا تكون بعض الصور خالية من حقوق الملكية، ولا ينبغي نشرها على الإنترنت.'
VIEW_TERMS['Sign up to MapBox to get a free token'] = 'سجّل في MapBox للحصول على رمز مجاني'
VIEW_TERMS['(Preview)'] = '(معاينة)'
VIEW_TERMS['All countries are supported.'] = 'كل الدول مدعومة.'
VIEW_TERMS['All currencies are supported.'] = 'كل العملات مدعومة.'
VIEW_TERMS["Don't worry, you can always change this setting later on the vendor's form. You also have the option to disable the feature for all vendors in the accounting settings."] = 'لا تقلق، يمكنك تغيير هذا الإعداد لاحقًا من نموذج المورّد. ولديك كذلك خيار تعطيل الميزة لكل المورّدين من إعدادات المحاسبة.'

# Fourth view batch: manufacturing, quality and shop floor - the apps the
# two fabrication companies carry and contracting does not.
SKIP.update({
    'RAM',
    'WIP',
    'Child MO',
    'Source MO',
    'Split MO',
})
VIEW_TERMS['Check Quality'] = 'فحص الجودة'
VIEW_TERMS['Final Product'] = 'المنتج النهائي'
VIEW_TERMS['Finished Product:'] = 'المنتج التام:'
VIEW_TERMS['Fail:'] = 'راسب:'
VIEW_TERMS['Pass:'] = 'ناجح:'
VIEW_TERMS['Manufacturing Order:'] = 'أمر التصنيع:'
VIEW_TERMS['Quantity to Produce:'] = 'الكمية المطلوب إنتاجها:'
VIEW_TERMS['Quantity Produced:'] = 'الكمية المنتجة:'
VIEW_TERMS['Production Date:'] = 'تاريخ الإنتاج:'
VIEW_TERMS['This workorder has conflicts'] = 'أمر العمل هذا به تعارضات'
VIEW_TERMS['This workorder is scheduled before its dependencies'] = 'أمر العمل هذا مجدول قبل ما يعتمد عليه'
VIEW_TERMS['This work order is done'] = 'أمر العمل هذا منجَز'
VIEW_TERMS['This work order is planned at the same time as other work orders in this work center'] = 'أمر العمل هذا مخطط في الوقت نفسه مع أوامر عمل أخرى في مركز العمل هذا'
VIEW_TERMS['This work order is planned before its blocked by work order(s)'] = 'أمر العمل هذا مخطط قبل أوامر العمل التي تحجبه'
VIEW_TERMS['To Plan'] = 'للتخطيط'
VIEW_TERMS['WORK ORDERS'] = 'أوامر العمل'
VIEW_TERMS['Work Order:'] = 'أمر العمل:'
VIEW_TERMS['Workorder Title...'] = 'عنوان أمر العمل...'
VIEW_TERMS['Workcenter:'] = 'مركز العمل:'
VIEW_TERMS['% of products'] = '% من المنتجات'
VIEW_TERMS['/ last'] = '/ الأخير'
VIEW_TERMS['A BoM of type Kit is not produced with a manufacturing order.'] = 'قائمة المواد من نوع طقم لا تُنتج بأمر تصنيع.'
VIEW_TERMS['Instead, it is used to decompose a BoM into its components when:'] = 'بل تُستخدم لتفكيك قائمة المواد إلى مكوناتها عندما:'
VIEW_TERMS['AVG:'] = 'المتوسط:'
VIEW_TERMS['STD:'] = 'الانحراف المعياري:'
VIEW_TERMS['Actual Duration'] = 'المدة الفعلية'
VIEW_TERMS['Add Operation'] = 'إضافة عملية'
VIEW_TERMS['Add component'] = 'إضافة مكوّن'
VIEW_TERMS['Analytical entries will be generated in real time for components and labour consumption.'] = 'ستُنشأ القيود التحليلية فوريًا لاستهلاك المكونات والعمالة.'
VIEW_TERMS['Are you sure you want to cancel these manufacturing orders? This action cannot be undone.'] = 'هل تريد بالتأكيد إلغاء أوامر التصنيع هذه؟ لا يمكن التراجع عن هذا الإجراء.'
VIEW_TERMS['Cancel Manufacturing Orders'] = 'إلغاء أوامر التصنيع'
VIEW_TERMS['Cancel these Orders'] = 'إلغاء هذه الأوامر'
VIEW_TERMS['By-Product To Register'] = 'منتج ثانوي للتسجيل'
VIEW_TERMS['Component To Register'] = 'مكوّن للتسجيل'
VIEW_TERMS['Close Production'] = 'إغلاق الإنتاج'
VIEW_TERMS['Consumed/To Consume'] = 'المستهلك/المطلوب استهلاكه'
VIEW_TERMS['Create To-Dos by Email'] = 'إنشاء مهام بالبريد الإلكتروني'
VIEW_TERMS['Creates new serial numbers'] = 'ينشئ أرقامًا تسلسلية جديدة'
VIEW_TERMS['Date at which you finished production.'] = 'التاريخ الذي أنهيت فيه الإنتاج.'
VIEW_TERMS['Deadline by Week'] = 'الموعد النهائي حسب الأسبوع'
VIEW_TERMS['Description:'] = 'الوصف:'
VIEW_TERMS['Display timer on work order cards in the shop floor app'] = 'إظهار المؤقت على بطاقات أوامر العمل في تطبيق أرضية الورشة'
VIEW_TERMS['Each operation can have multiple steps (scan products, view instructions) or even quality checks.'] = 'يمكن أن تتضمن كل عملية خطوات متعددة (مسح المنتجات، عرض التعليمات) أو حتى فحوص جودة.'
VIEW_TERMS['Edit Serial Numbers'] = 'تعديل الأرقام التسلسلية'
VIEW_TERMS['Edit generated serial numbers'] = 'تعديل الأرقام التسلسلية المولَّدة'
VIEW_TERMS['Generate Lot Number'] = 'توليد رقم دفعة'
VIEW_TERMS['Generate BOM'] = 'توليد قائمة مواد'
VIEW_TERMS['Effectiveness Category:'] = 'فئة الفاعلية:'
VIEW_TERMS['Extra BoM Cost'] = 'تكلفة إضافية لقائمة المواد'
VIEW_TERMS['Is a Blocking Reason?'] = 'سبب حاجب؟'
VIEW_TERMS['Measure:'] = 'القياس:'
VIEW_TERMS['Modifying the quantity to produce will also modify the quantities of components to consume for this manufacturing order.'] = 'تعديل الكمية المطلوب إنتاجها سيعدّل كذلك كميات المكونات المطلوب استهلاكها لأمر التصنيع هذا.'
VIEW_TERMS['Planning Issues'] = 'مشكلات التخطيط'
VIEW_TERMS['Post WIP'] = 'ترحيل الإنتاج تحت التشغيل'
VIEW_TERMS['Post Manufacturing WIP'] = 'ترحيل الإنتاج تحت التشغيل للتصنيع'
VIEW_TERMS['Print Shop Floor demo sheet'] = 'طباعة ورقة أرضية الورشة التجريبية'
VIEW_TERMS['Print barcode commands'] = 'طباعة أوامر الباركود'
VIEW_TERMS['Products not associated with a kit'] = 'منتجات غير مرتبطة بطقم'
VIEW_TERMS['Quality Alerts:'] = 'تنبيهات الجودة:'
VIEW_TERMS['Run your Shop Floor with work orders for each operation defined on your bill of material.'] = 'أدِر أرضية الورشة بأوامر عمل لكل عملية معرَّفة في قائمة المواد.'
VIEW_TERMS['Search BoM Line'] = 'البحث في سطور قائمة المواد'
VIEW_TERMS['Send an email to'] = 'إرسال بريد إلكتروني إلى'
VIEW_TERMS['Set to In Progress'] = 'التعيين كجارٍ'
VIEW_TERMS['Split Manufacturing Order'] = 'تقسيم أمر التصنيع'
VIEW_TERMS["Split the manufacturing order if you expect to process the remaining quantities later. Don't split if you won't process the remaining products."] = 'قسّم أمر التصنيع إذا كنت تتوقع معالجة الكميات المتبقية لاحقًا. ولا تقسّمه إذا لم تكن ستعالج المنتجات المتبقية.'
VIEW_TERMS['Start/Stop'] = 'بدء/إيقاف'
VIEW_TERMS['Start:'] = 'البداية:'
VIEW_TERMS['Stop:'] = 'النهاية:'
VIEW_TERMS['Sub Assemblies'] = 'التجميعات الفرعية'
VIEW_TERMS['Suppliers'] = 'المورّدون'
VIEW_TERMS['Test Type:'] = 'نوع الاختبار:'
VIEW_TERMS['Tested by:'] = 'اختبره:'
VIEW_TERMS['Tested on:'] = 'تاريخ الاختبار:'
VIEW_TERMS['Title...'] = 'العنوان...'
VIEW_TERMS['Total To Produce'] = 'إجمالي المطلوب إنتاجه'
VIEW_TERMS['Total Produced'] = 'إجمالي المنتج'
VIEW_TERMS['Total Remaining'] = 'إجمالي المتبقي'
VIEW_TERMS['Update Quantities & Validate'] = 'تحديث الكميات والتصديق'
VIEW_TERMS['Want to include others? Add their email addresses in the'] = 'تريد إشراك آخرين؟ أضف عناوين بريدهم في'
VIEW_TERMS["field — they'll be added as assignees."] = 'الحقل — وسيُضافون كمسؤولين.'
VIEW_TERMS['to create a to-do for yourself.'] = 'لإنشاء مهمة لنفسك.'
VIEW_TERMS['You consumed a different quantity than expected for the following products and/or consumed a product that is not included in the bill of materials. Please confirm it has been done on purpose.'] = 'استهلكت كمية مختلفة عن المتوقع للمنتجات التالية و/أو استهلكت منتجًا غير مدرج في قائمة المواد. يُرجى تأكيد أن ذلك كان مقصودًا.'
VIEW_TERMS['e.g. Check Dimensions'] = 'مثال: فحص الأبعاد'
VIEW_TERMS['e.g. Quarantine, Second Inspection'] = 'مثال: حجر، فحص ثانٍ'
