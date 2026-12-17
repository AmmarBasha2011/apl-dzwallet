# مكتبة dzwallet للغة APL

مكتبة dzwallet للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `dzwallet`.

## التثبيت

```
عمار مكتبة تحميل dzwallet
```

أو من داخل مشروعك:

```apl
استورد dzwallet
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `dzwallet`، فلازم تكون متسطبة:

```
pip install dzwallet
```

## الكلمات اللي بتضيفها

**22 عنصراً عربياً** (الدوال: 22، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `دزواليت_كلينت_إلى_فورم` | `dzwallet.client.to_form` | دالة |
| `دزواليت_كلينت_افتراضي_ترانسبورت` | `dzwallet.client.default_transport` | دالة |
| `دزواليت_كلينت_بارس_يبن_فورم` | `dzwallet.client.parse_ipn_form` | دالة |
| `دزواليت_كلينت_بيمينت_ستاتوس` | `dzwallet.client.PaymentStatus` | دالة |
| `دزواليت_كلينت_بيمينت_لينك` | `dzwallet.client.PaymentLink` | دالة |
| `دزواليت_كلينت_دز_واليت` | `dzwallet.client.DzWallet` | دالة |
| `دزواليت_كلينت_دز_واليت_إنشاء_بيمينت_لينك` | `dzwallet.client.DzWallet.create_payment_link` | دالة |
| `دزواليت_كلينت_دز_واليت_بيمينت_ستاتوس` | `dzwallet.client.DzWallet.payment_status` | دالة |
| `دزواليت_كلينت_دز_واليت_بيمينت_لينك` | `dzwallet.client.DzWallet.payment_link` | دالة |
| `دزواليت_كلينت_دز_واليت_جديد_يدينتيفير` | `dzwallet.client.DzWallet.new_identifier` | دالة |
| `دزواليت_كلينت_دز_واليت_ريكتيفات_بيمينت_لينك` | `dzwallet.client.DzWallet.reactivate_payment_link` | دالة |
| `دزواليت_كلينت_دز_واليت_سيجناتور` | `dzwallet.client.DzWallet.signature` | دالة |
| `دزواليت_كلينت_دز_واليت_فيريفي_نوتيفيكاتيون` | `dzwallet.client.DzWallet.verify_notification` | دالة |
| `دزواليت_كلينت_دز_واليت_فيريفي_ويبهوك` | `dzwallet.client.DzWallet.verify_webhook` | دالة |
| `دزواليت_كلينت_دز_واليت_فيريفي_يبن` | `dzwallet.client.DzWallet.verify_ipn` | دالة |
| `دزواليت_كلينت_دز_واليت_ينيتيات_بيمينت` | `dzwallet.client.DzWallet.initiate_payment` | دالة |
| `دزواليت_كلينت_يبن` | `dzwallet.client.Ipn` | دالة |
| `دزواليت_يرورس_ابي_خطأ` | `dzwallet.errors.ApiError` | دالة |
| `دزواليت_يرورس_دز_واليت_خطأ` | `dzwallet.errors.DzWalletError` | دالة |
| `دزواليت_يرورس_كونفيجوراتيون_خطأ` | `dzwallet.errors.ConfigurationError` | دالة |
| `دزواليت_يرورس_كونيكتيون_فيليد` | `dzwallet.errors.ConnectionFailed` | دالة |
| `دزواليت_يرورس_ينفاليد_سيجناتور_خطأ` | `dzwallet.errors.InvalidSignatureError` | دالة |
