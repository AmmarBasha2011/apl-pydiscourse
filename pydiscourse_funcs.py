"""مولّد تلقائياً — مكتبة pydiscourse لـ APL.

مكتبة pydiscourse للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pydiscourse، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYDISCOURSE_FUNCS = {
    "بيديسكاورس_سو_سو_بيلود": "pydiscourse.sso.sso_payload",
    "بيديسكاورس_سو_سو_ريديريكت_ورل": "pydiscourse.sso.sso_redirect_url",
    "بيديسكاورس_سو_سو_فاليدات": "pydiscourse.sso.sso_validate",
    "بيديسكاورس_كلينت_ديسكاورس_كلينت": "pydiscourse.client.DiscourseClient",
    "بيديسكاورس_كلينت_ديسكاورس_كلينت_أضف_جمّع_ميمبير": "pydiscourse.client.DiscourseClient.add_group_member",
    "بيديسكاورس_كلينت_ديسكاورس_كلينت_أضف_جمّع_ميمبيرس": "pydiscourse.client.DiscourseClient.add_group_members",
    "بيديسكاورس_كلينت_ديسكاورس_كلينت_أضف_جمّع_ونير": "pydiscourse.client.DiscourseClient.add_group_owner",
    "بيديسكاورس_كلينت_ديسكاورس_كلينت_أضف_جمّع_ونيرس": "pydiscourse.client.DiscourseClient.add_group_owners",
    "بيديسكاورس_كلينت_ديسكاورس_كلينت_أضف_وسير_إلى_جمّع": "pydiscourse.client.DiscourseClient.add_user_to_group",
    "بيديسكاورس_كلينت_ديسكاورس_كلينت_إنشاء_بوست": "pydiscourse.client.DiscourseClient.create_post",
    "بيديسكاورس_كلينت_ديسكاورس_كلينت_إنشاء_جمّع": "pydiscourse.client.DiscourseClient.create_group",
    "بيديسكاورس_كلينت_ديسكاورس_كلينت_إنشاء_سيت_كوستوميزاتيون": "pydiscourse.client.DiscourseClient.create_site_customization",
    "بيديسكاورس_كلينت_ديسكاورس_كلينت_إنشاء_كاتيجوري": "pydiscourse.client.DiscourseClient.create_category",
    "بيديسكاورس_كلينت_ديسكاورس_كلينت_إنشاء_كولور_ستشيم": "pydiscourse.client.DiscourseClient.create_color_scheme",
    "بيديسكاورس_كلينت_ديسكاورس_كلينت_إنشاء_وسير": "pydiscourse.client.DiscourseClient.create_user",
    "بيديسكاورس_كلينت_ديسكاورس_كلينت_اباوت": "pydiscourse.client.DiscourseClient.about",
    "بيديسكاورس_كلينت_ديسكاورس_كلينت_ابروف": "pydiscourse.client.DiscourseClient.approve",
    "بيديسكاورس_كلينت_ديسكاورس_كلينت_احذف_توبيك": "pydiscourse.client.DiscourseClient.delete_topic",
    "بيديسكاورس_كلينت_ديسكاورس_كلينت_احذف_جمّع": "pydiscourse.client.DiscourseClient.delete_group",
    "بيديسكاورس_كلينت_ديسكاورس_كلينت_احذف_جمّع_ميمبير": "pydiscourse.client.DiscourseClient.delete_group_member",
    "بيديسكاورس_كلينت_ديسكاورس_كلينت_احذف_جمّع_ونير": "pydiscourse.client.DiscourseClient.delete_group_owner",
    "بيديسكاورس_كلينت_ديسكاورس_كلينت_احذف_كاتيجوري": "pydiscourse.client.DiscourseClient.delete_category",
    "بيديسكاورس_كلينت_ديسكاورس_كلينت_احذف_وسير": "pydiscourse.client.DiscourseClient.delete_user",
    "بيديسكاورس_كلينت_ديسكاورس_كلينت_انونيميز": "pydiscourse.client.DiscourseClient.anonymize",
    "بيديسكاورس_كلينت_ديسكاورس_كلينت_بادجيس": "pydiscourse.client.DiscourseClient.badges",
    "بيديسكاورس_كلينت_ديسكاورس_كلينت_بريفات_ميساجيس": "pydiscourse.client.DiscourseClient.private_messages",
    "بيديسكاورس_كلينت_ديسكاورس_كلينت_بريفات_ميساجيس_ونريد": "pydiscourse.client.DiscourseClient.private_messages_unread",
    "بيديسكاورس_كلينت_ديسكاورس_كلينت_بلوك": "pydiscourse.client.DiscourseClient.block",
    "بيديسكاورس_كلينت_ديسكاورس_كلينت_بوست": "pydiscourse.client.DiscourseClient.post",
    "بيديسكاورس_كلينت_ديسكاورس_كلينت_بوست_اكتيون_وسيرس": "pydiscourse.client.DiscourseClient.post_action_users",
    "بيديسكاورس_كلينت_ديسكاورس_كلينت_بوست_حسب_رقم": "pydiscourse.client.DiscourseClient.post_by_number",
    "بيديسكاورس_كلينت_ديسكاورس_كلينت_بوست_حسب_يد": "pydiscourse.client.DiscourseClient.post_by_id",
    "بيديسكاورس_كلينت_ديسكاورس_كلينت_بوستس": "pydiscourse.client.DiscourseClient.posts",
    "بيديسكاورس_كلينت_ديسكاورس_كلينت_بيانات_يكسبلورير_كويري": "pydiscourse.client.DiscourseClient.data_explorer_query",
    "بيديسكاورس_كلينت_ديسكاورس_كلينت_بيك_افاتار": "pydiscourse.client.DiscourseClient.pick_avatar",
    "بيديسكاورس_كلينت_ديسكاورس_كلينت_تاج_جمّع": "pydiscourse.client.DiscourseClient.tag_group",
    "بيديسكاورس_كلينت_ديسكاورس_كلينت_تروست_ليفيل": "pydiscourse.client.DiscourseClient.trust_level",
    "بيديسكاورس_كلينت_ديسكاورس_كلينت_تروست_ليفيل_قفل": "pydiscourse.client.DiscourseClient.trust_level_lock",
    "بيديسكاورس_كلينت_ديسكاورس_كلينت_تزامن_سو": "pydiscourse.client.DiscourseClient.sync_sso",
    "بيديسكاورس_كلينت_ديسكاورس_كلينت_توب_توبيكس": "pydiscourse.client.DiscourseClient.top_topics",
    "بيديسكاورس_كلينت_ديسكاورس_كلينت_توبيك": "pydiscourse.client.DiscourseClient.topic",
    "بيديسكاورس_كلينت_ديسكاورس_كلينت_توبيك_بوستس": "pydiscourse.client.DiscourseClient.topic_posts",
    "بيديسكاورس_كلينت_ديسكاورس_كلينت_توبيك_تيمينجس": "pydiscourse.client.DiscourseClient.topic_timings",
    "بيديسكاورس_كلينت_ديسكاورس_كلينت_توبيكس_حسب": "pydiscourse.client.DiscourseClient.topics_by",
    "بيديسكاورس_كلينت_ديسكاورس_كلينت_توجل_جرافاتار": "pydiscourse.client.DiscourseClient.toggle_gravatar",
    "بيديسكاورس_كلينت_ديسكاورس_كلينت_جديد_توبيكس": "pydiscourse.client.DiscourseClient.new_topics",
    "بيديسكاورس_كلينت_ديسكاورس_كلينت_جرانت_بادج_إلى": "pydiscourse.client.DiscourseClient.grant_badge_to",
    "بيديسكاورس_كلينت_ديسكاورس_كلينت_جراوبس": "pydiscourse.client.DiscourseClient.groups",
    "بيديسكاورس_كلينت_ديسكاورس_كلينت_جلب_سيت_سيتينجس": "pydiscourse.client.DiscourseClient.get_site_settings",
    "بيديسكاورس_كلينت_ديسكاورس_كلينت_جلب_سيت_معلومات": "pydiscourse.client.DiscourseClient.get_site_info",
    "بيديسكاورس_كلينت_ديسكاورس_كلينت_جمّع": "pydiscourse.client.DiscourseClient.group",
    "بيديسكاورس_كلينت_ديسكاورس_كلينت_جمّع_ميمبيرس": "pydiscourse.client.DiscourseClient.group_members",
    "بيديسكاورس_كلينت_ديسكاورس_كلينت_جمّع_ونيرس": "pydiscourse.client.DiscourseClient.group_owners",
    "بيديسكاورس_كلينت_ديسكاورس_كلينت_جينيرات_ابي_مفتاح": "pydiscourse.client.DiscourseClient.generate_api_key",
    "بيديسكاورس_كلينت_ديسكاورس_كلينت_حدّث_افاتار": "pydiscourse.client.DiscourseClient.update_avatar",
    "بيديسكاورس_كلينت_ديسكاورس_كلينت_حدّث_افاتار_فروم_ورل": "pydiscourse.client.DiscourseClient.update_avatar_from_url",
    "بيديسكاورس_كلينت_ديسكاورس_كلينت_حدّث_افاتار_يماج": "pydiscourse.client.DiscourseClient.update_avatar_image",
    "بيديسكاورس_كلينت_ديسكاورس_كلينت_حدّث_بوست": "pydiscourse.client.DiscourseClient.update_post",
    "بيديسكاورس_كلينت_ديسكاورس_كلينت_حدّث_توبيك": "pydiscourse.client.DiscourseClient.update_topic",
    "بيديسكاورس_كلينت_ديسكاورس_كلينت_حدّث_توبيك_ستاتوس": "pydiscourse.client.DiscourseClient.update_topic_status",
    "بيديسكاورس_كلينت_ديسكاورس_كلينت_حدّث_كاتيجوري": "pydiscourse.client.DiscourseClient.update_category",
    "بيديسكاورس_كلينت_ديسكاورس_كلينت_حدّث_وسير": "pydiscourse.client.DiscourseClient.update_user",
    "بيديسكاورس_كلينت_ديسكاورس_كلينت_حدّث_وسيرنام": "pydiscourse.client.DiscourseClient.update_username",
    "بيديسكاورس_كلينت_ديسكاورس_كلينت_حدّث_يميل": "pydiscourse.client.DiscourseClient.update_email",
    "بيديسكاورس_كلينت_ديسكاورس_كلينت_حسب_يكستيرنال_يد": "pydiscourse.client.DiscourseClient.by_external_id",
    "بيديسكاورس_كلينت_ديسكاورس_كلينت_ريسيت_بومب_تاريخ": "pydiscourse.client.DiscourseClient.reset_bump_date",
    "بيديسكاورس_كلينت_ديسكاورس_كلينت_سجل_اوت": "pydiscourse.client.DiscourseClient.log_out",
    "بيديسكاورس_كلينت_ديسكاورس_كلينت_سوسبيند": "pydiscourse.client.DiscourseClient.suspend",
    "بيديسكاورس_كلينت_ديسكاورس_كلينت_سيت_سيتينجس": "pydiscourse.client.DiscourseClient.site_settings",
    "بيديسكاورس_كلينت_ديسكاورس_كلينت_سيرتش": "pydiscourse.client.DiscourseClient.search",
    "بيديسكاورس_كلينت_ديسكاورس_كلينت_ضبط_بريفيرينك": "pydiscourse.client.DiscourseClient.set_preference",
    "بيديسكاورس_كلينت_ديسكاورس_كلينت_عطّل": "pydiscourse.client.DiscourseClient.deactivate",
    "بيديسكاورس_كلينت_ديسكاورس_كلينت_فعّل": "pydiscourse.client.DiscourseClient.activate",
    "بيديسكاورس_كلينت_ديسكاورس_كلينت_قائمة_وسيرس": "pydiscourse.client.DiscourseClient.list_users",
    "بيديسكاورس_كلينت_ديسكاورس_كلينت_كاتيجوري": "pydiscourse.client.DiscourseClient.category",
    "بيديسكاورس_كلينت_ديسكاورس_كلينت_كاتيجوري_توبيكس": "pydiscourse.client.DiscourseClient.category_topics",
    "بيديسكاورس_كلينت_ديسكاورس_كلينت_كاتيجوري_لاتيست_توبيكس": "pydiscourse.client.DiscourseClient.category_latest_topics",
    "بيديسكاورس_كلينت_ديسكاورس_كلينت_كاتيجوريس": "pydiscourse.client.DiscourseClient.categories",
    "بيديسكاورس_كلينت_ديسكاورس_كلينت_كوستوميز_سيت_تيكستس": "pydiscourse.client.DiscourseClient.customize_site_texts",
    "بيديسكاورس_كلينت_ديسكاورس_كلينت_كولور_ستشيميس": "pydiscourse.client.DiscourseClient.color_schemes",
    "بيديسكاورس_كلينت_ديسكاورس_كلينت_لاتيست_بوستس": "pydiscourse.client.DiscourseClient.latest_posts",
    "بيديسكاورس_كلينت_ديسكاورس_كلينت_لاتيست_توبيكس": "pydiscourse.client.DiscourseClient.latest_topics",
    "بيديسكاورس_كلينت_ديسكاورس_كلينت_نوتيفيكاتيونس": "pydiscourse.client.DiscourseClient.notifications",
    "بيديسكاورس_كلينت_ديسكاورس_كلينت_هوت_توبيكس": "pydiscourse.client.DiscourseClient.hot_topics",
    "بيديسكاورس_كلينت_ديسكاورس_كلينت_وبلود_يماج": "pydiscourse.client.DiscourseClient.upload_image",
    "بيديسكاورس_كلينت_ديسكاورس_كلينت_وسير": "pydiscourse.client.DiscourseClient.user",
    "بيديسكاورس_كلينت_ديسكاورس_كلينت_وسير_اكتيونس": "pydiscourse.client.DiscourseClient.user_actions",
    "بيديسكاورس_كلينت_ديسكاورس_كلينت_وسير_بادجيس": "pydiscourse.client.DiscourseClient.user_badges",
    "بيديسكاورس_كلينت_ديسكاورس_كلينت_وسير_حسب_يد": "pydiscourse.client.DiscourseClient.user_by_id",
    "بيديسكاورس_كلينت_ديسكاورس_كلينت_وسير_حسب_يكستيرنال_يد": "pydiscourse.client.DiscourseClient.user_by_external_id",
    "بيديسكاورس_كلينت_ديسكاورس_كلينت_وسير_حسب_يميل": "pydiscourse.client.DiscourseClient.user_by_email",
    "بيديسكاورس_كلينت_ديسكاورس_كلينت_وسير_كل": "pydiscourse.client.DiscourseClient.user_all",
    "بيديسكاورس_كلينت_ديسكاورس_كلينت_وسير_يميلس": "pydiscourse.client.DiscourseClient.user_emails",
    "بيديسكاورس_كلينت_ديسكاورس_كلينت_وسيرس": "pydiscourse.client.DiscourseClient.users",
    "بيديسكاورس_كلينت_ديسكاورس_كلينت_ونسوسبيند": "pydiscourse.client.DiscourseClient.unsuspend",
    "بيديسكاورس_كلينت_ديسكاورس_كلينت_ينفيت": "pydiscourse.client.DiscourseClient.invite",
    "بيديسكاورس_كلينت_ديسكاورس_كلينت_ينفيت_لينك": "pydiscourse.client.DiscourseClient.invite_link",
    "بيديسكاورس_كلينت_ديسكاورس_كلينت_ينفيت_وسير_إلى_توبيك": "pydiscourse.client.DiscourseClient.invite_user_to_topic",
    "بيديسكاورس_كلينت_نو": "pydiscourse.client.now",
    "بيديسكاورس_مين_ديسكاورس_كمد": "pydiscourse.main.DiscourseCmd",
    "بيديسكاورس_مين_ديسكاورس_كمد_بوستكمد": "pydiscourse.main.DiscourseCmd.postcmd",
    "بيديسكاورس_مين_مين": "pydiscourse.main.main",
    "بيديسكاورس_يكسيبتيونس_ديسكاورس_خطأ": "pydiscourse.exceptions.DiscourseError",
    "بيديسكاورس_يكسيبتيونس_ديسكاورس_سيرفير_خطأ": "pydiscourse.exceptions.DiscourseServerError",
    "بيديسكاورس_يكسيبتيونس_ديسكاورس_كلينت_خطأ": "pydiscourse.exceptions.DiscourseClientError",
    "بيديسكاورس_يكسيبتيونس_ديسكاورس_معدل_ليميتيد_خطأ": "pydiscourse.exceptions.DiscourseRateLimitedError",
}

PYDISCOURSE_CONSTS = {
    "بيديسكاورس_كلينت_GET": "pydiscourse.client.GET",
    "بيديسكاورس_كلينت_POST": "pydiscourse.client.POST",
    "بيديسكاورس_كلينت_PUT": "pydiscourse.client.PUT",
    "بيديسكاورس_كلينت_احذف": "pydiscourse.client.DELETE",
}

IMPORT_MODULES = ['pydiscourse', 'pydiscourse.client', 'pydiscourse.exceptions', 'pydiscourse.main', 'pydiscourse.sso']
IMPORT_CHECK = r"(?<![\w.])(?:pydiscourse)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYDISCOURSE_HELP = [
    "# pydiscourse - مكتبة pydiscourse للغة APL",
]

_PYDISCOURSE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pydiscourse_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYDISCOURSE_CONSTS:
        return PYDISCOURSE_CONSTS[word]
    if word in PYDISCOURSE_FUNCS:
        return PYDISCOURSE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYDISCOURSE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYDISCOURSE_TOKEN.sub(_pydiscourse_replace, text)
