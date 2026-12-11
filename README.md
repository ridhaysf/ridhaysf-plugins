# بلقنات رضا يوسف

مكان واحد لكل البلقنات. تضيفه مرة وحدة، وأي تحديث يوصلك لحاله.

| البلقن | شنو فيه |
|---|---|
| [`content-engine`](https://github.com/ridhaysf/content-engine) | مصنع المحتوى: هويتك، لوحة أخبار، كاروسيل بغلاف مصمم من الخبر، تعريب بوستات انستقرام، نشر بأمر واحد عبر بلوتاتو، ووكلاء: استوديو إعلان المنتجات ومدير الجودة. (مو المنصة الكاملة — هذي أدوات الكاروسيل والنشر بس.) |
| [`video-ad-montage`](https://github.com/ridhaysf/video-ad-montage) | 6 سكلات فيديو: ريل من فيديو كلام، موشن 3D، بودكاست، مونتاج على الإيقاع، أغلفة وثمبنيل، ودافنشي ريزولف. |
| [`reels-script`](https://github.com/ridhaysf/reels-script) | سكلين: السكربت الإيقاعي للريلز (هوك، ورتم، ووضع «يابنق») بلهجتك، وستوري بورد يحوّل أي سكربت للقطات برسمة سكتش لكل لقطة. |
| [`trips-sort`](https://github.com/ridhaysf/trips-sort) | مرتب الرحلات: يرتب صور رحلتك من تطبيق الصور بالماك حسب المدينة والفعالية، بشاشة متحركة وألبومات تطلع بالآيفون. |
| [`live-stage`](https://github.com/ridhaysf/live-stage) | السبورة اللايف (وايت بورد): عرض يمشي بصوتك وحركة إيدك بالكاميرا، وهايكو يرسم وأنت تتكلم، وتصويت الجمهور بالباركود أو بالتلويح، وأفكار جاهزة للمعلمين. |
| [`xray-mirror`](https://github.com/ridhaysf/xray-mirror) | مراية الأشعة: ارفع إيدك جدام الكاميرا وشوف العظام والعضلات والأوتار والأوعية، وتبدّل بينها بصوتك. |

## التثبيت

<p align="center"><img src="assets/add-marketplace.gif" width="300" alt="شلون تضيف الماركت بليس"></p>

**من claude.ai أو تطبيق الديسكتوب** (يوصل الويب والديسكتوب والجوال):
1. Customize ← Plugins ← Add ← Add marketplace
2. انسخ هذا والصقه (اضغط زر النسخ على يمين المربع):

<div dir="ltr">

```
ridhaysf/ridhaysf-plugins
```

</div>

3. فعّل **Sync automatically**، وأضف البلقن اللي تبيه.

**من الطرفية (Claude Code):**
```bash
claude plugin marketplace add ridhaysf/ridhaysf-plugins
claude plugin install content-engine@ridhaysf-plugins
claude plugin install video-ad-montage@ridhaysf-plugins
claude plugin install live-stage@ridhaysf-plugins
claude plugin install xray-mirror@ridhaysf-plugins
claude plugin install reels-script@ridhaysf-plugins
claude plugin install trips-sort@ridhaysf-plugins
```

## ملاحظات
- المهارات والأوامر تظهر بكل التطبيقات. الوكلاء (agents) تشتغل بـCowork وClaude Code بس.
- شاشة العرض الحي تحتاج لابتوب فيه كروم وبايثون، وكلود كود مسجّل دخول عشان هايكو.
- رسم الفيديو (ffmpeg، كروم، دافنشي) يحتاج جهاز. على الجوال يقرا التعليمات ويستخدم بدائل السحابة حسب سكل الفيديو.
- التحديث: كل نسخة جديدة لازم يرتفع رقمها بـ`plugin.json` (وإلا ما يوصل أحد التحديث).
