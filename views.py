from django.shortcuts import render

def index(request):
    links = [
        {
            "id": "youtube",
            "title": "YouTube kanal",
            "emoji": "❤️",
            "badge": "Videolar & Strimlar",
            "desc": "Manty Standoff 2 master-klasslari, qiziqarli lahzalar, xaydautlar va kastomkalar!",
            "url": "http://www.youtube.com/@Manty_nt",
            "display_url": "www.youtube.com/@Manty_nt",
            "stats": "Rasmiy kanal",
            "icon": "fa-youtube",
            "btn_color": "btn-red"
        },
        {
            "id": "telegram",
            "title": "Telegram kanal",
            "emoji": "🔥",
            "badge": "Asosiy Kanal",
            "desc": "Barcha yangiliklar, maxsus postlar, e'lonlar va Standoff 2 yangiliklari birinchi bo'lib!",
            "url": "https://t.me/Manty_YT",
            "display_url": "t.me/Manty_YT",
            "stats": "Asosiy jamoa",
            "icon": "fa-paper-plane",
            "btn_color": "btn-blue"
        },
        {
            "id": "tiktok",
            "title": "TikTok kanal",
            "emoji": "⚡",
            "badge": "Shorts & Kliplar",
            "desc": "Eng qiziqarli Standoff 2 lahzalari, qisqa trend videolar va ommabop roliklar.",
            "url": "https://www.tiktok.com/@manty_nt1?_r=1&_t=ZN-93oNkGVQaxS",
            "display_url": "tiktok.com/@manty_nt1",
            "stats": "Trend videolar",
            "icon": "fa-tiktok",
            "btn_color": "btn-cyan"
        }
    ]
    return render(request, 'index.html', {'links': links})