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
    """
    if term in SKIP:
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
