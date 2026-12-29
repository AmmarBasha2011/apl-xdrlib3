Last updated: 2026-12-05

# مكتبة xdrlib3 للغة APL

مكتبة xdrlib3 للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `xdrlib3`.

## التثبيت

```
عمار مكتبة تحميل xdrlib3
```

أو من داخل مشروعك:

```apl
استورد xdrlib3
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `xdrlib3`، فلازم تكون متسطبة:

```
pip install xdrlib3
```

## الكلمات اللي بتضيفها

**45 عنصراً عربياً** (الدوال: 45، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كسدرليب_3_باكير` | `xdrlib3.Packer` | دالة |
| `كسدرليب_3_باكير_باك_اري` | `xdrlib3.Packer.pack_array` | دالة |
| `كسدرليب_3_باكير_باك_بايتات` | `xdrlib3.Packer.pack_bytes` | دالة |
| `كسدرليب_3_باكير_باك_داوبل` | `xdrlib3.Packer.pack_double` | دالة |
| `كسدرليب_3_باكير_باك_صحيح` | `xdrlib3.Packer.pack_int` | دالة |
| `كسدرليب_3_باكير_باك_عشري` | `xdrlib3.Packer.pack_float` | دالة |
| `كسدرليب_3_باكير_باك_فاري` | `xdrlib3.Packer.pack_farray` | دالة |
| `كسدرليب_3_باكير_باك_فسترينج` | `xdrlib3.Packer.pack_fstring` | دالة |
| `كسدرليب_3_باكير_باك_فوباكوي` | `xdrlib3.Packer.pack_fopaque` | دالة |
| `كسدرليب_3_باكير_باك_قائمة` | `xdrlib3.Packer.pack_list` | دالة |
| `كسدرليب_3_باكير_باك_منطقي` | `xdrlib3.Packer.pack_bool` | دالة |
| `كسدرليب_3_باكير_باك_نص` | `xdrlib3.Packer.pack_string` | دالة |
| `كسدرليب_3_باكير_باك_هيبير` | `xdrlib3.Packer.pack_hyper` | دالة |
| `كسدرليب_3_باكير_باك_وباكوي` | `xdrlib3.Packer.pack_opaque` | دالة |
| `كسدرليب_3_باكير_باك_وهيبير` | `xdrlib3.Packer.pack_uhyper` | دالة |
| `كسدرليب_3_باكير_باك_وينت` | `xdrlib3.Packer.pack_uint` | دالة |
| `كسدرليب_3_باكير_باك_ينوم` | `xdrlib3.Packer.pack_enum` | دالة |
| `كسدرليب_3_باكير_جلب_بوف` | `xdrlib3.Packer.get_buf` | دالة |
| `كسدرليب_3_باكير_جلب_بوفير` | `xdrlib3.Packer.get_buffer` | دالة |
| `كسدرليب_3_باكير_ريسيت` | `xdrlib3.Packer.reset` | دالة |
| `كسدرليب_3_خطأ` | `xdrlib3.Error` | دالة |
| `كسدرليب_3_ريس_كونفيرسيون_خطأ` | `xdrlib3.raise_conversion_error` | دالة |
| `كسدرليب_3_كونفيرسيون_خطأ` | `xdrlib3.ConversionError` | دالة |
| `كسدرليب_3_ونباكير` | `xdrlib3.Unpacker` | دالة |
| `كسدرليب_3_ونباكير_جلب_بوسيتيون` | `xdrlib3.Unpacker.get_position` | دالة |
| `كسدرليب_3_ونباكير_جلب_بوفير` | `xdrlib3.Unpacker.get_buffer` | دالة |
| `كسدرليب_3_ونباكير_دون` | `xdrlib3.Unpacker.done` | دالة |
| `كسدرليب_3_ونباكير_ريسيت` | `xdrlib3.Unpacker.reset` | دالة |
| `كسدرليب_3_ونباكير_ضبط_بوسيتيون` | `xdrlib3.Unpacker.set_position` | دالة |
| `كسدرليب_3_ونباكير_ونباك_اري` | `xdrlib3.Unpacker.unpack_array` | دالة |
| `كسدرليب_3_ونباكير_ونباك_بايتات` | `xdrlib3.Unpacker.unpack_bytes` | دالة |
| `كسدرليب_3_ونباكير_ونباك_داوبل` | `xdrlib3.Unpacker.unpack_double` | دالة |
| `كسدرليب_3_ونباكير_ونباك_صحيح` | `xdrlib3.Unpacker.unpack_int` | دالة |
| `كسدرليب_3_ونباكير_ونباك_عشري` | `xdrlib3.Unpacker.unpack_float` | دالة |
| `كسدرليب_3_ونباكير_ونباك_فاري` | `xdrlib3.Unpacker.unpack_farray` | دالة |
| `كسدرليب_3_ونباكير_ونباك_فسترينج` | `xdrlib3.Unpacker.unpack_fstring` | دالة |
| `كسدرليب_3_ونباكير_ونباك_فوباكوي` | `xdrlib3.Unpacker.unpack_fopaque` | دالة |
| `كسدرليب_3_ونباكير_ونباك_قائمة` | `xdrlib3.Unpacker.unpack_list` | دالة |
| `كسدرليب_3_ونباكير_ونباك_منطقي` | `xdrlib3.Unpacker.unpack_bool` | دالة |
| `كسدرليب_3_ونباكير_ونباك_نص` | `xdrlib3.Unpacker.unpack_string` | دالة |
| `كسدرليب_3_ونباكير_ونباك_هيبير` | `xdrlib3.Unpacker.unpack_hyper` | دالة |
| `كسدرليب_3_ونباكير_ونباك_وباكوي` | `xdrlib3.Unpacker.unpack_opaque` | دالة |
| `كسدرليب_3_ونباكير_ونباك_وهيبير` | `xdrlib3.Unpacker.unpack_uhyper` | دالة |
| `كسدرليب_3_ونباكير_ونباك_وينت` | `xdrlib3.Unpacker.unpack_uint` | دالة |
| `كسدرليب_3_ونباكير_ونباك_ينوم` | `xdrlib3.Unpacker.unpack_enum` | دالة |
