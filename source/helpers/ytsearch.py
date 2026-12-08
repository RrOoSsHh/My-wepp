# -*- coding: utf-8 -*-
"""
بديل مكتبة youtube_search (وقفت تشتغل لأن يوتيوب غيّر شكل الصفحة).
نفس الواجهة: YoutubeSearch(query, max_results=N).to_dict()
-> قائمة فيها: id, title, duration ("3:45" او "1:02:03"), channel, url_suffix
البحث عن طريق yt-dlp (نفس المكتبة المستخدمة للتحميل).
"""
import yt_dlp


def _fmt_duration(sec):
    sec = int(sec or 0)
    h, mi, s = sec // 3600, sec % 3600 // 60, sec % 60
    return f'{h}:{mi:02d}:{s:02d}' if h else f'{mi}:{s:02d}'


class YoutubeSearch:
    def __init__(self, search_terms: str, max_results=None):
        n = int(max_results or 10)
        opts = {'quiet': True, 'no_warnings': True, 'extract_flat': True,
                'skip_download': True, 'noprogress': True}
        with yt_dlp.YoutubeDL(opts) as ydl:
            info = ydl.extract_info(f'ytsearch{n}:{search_terms}', download=False)
        self.videos = []
        for e in (info or {}).get('entries') or []:
            if not e or not e.get('id'):
                continue
            self.videos.append({
                'id': e['id'],
                'title': e.get('title') or '',
                'duration': _fmt_duration(e.get('duration')),
                'channel': e.get('channel') or e.get('uploader') or '',
                'url_suffix': f"/watch?v={e['id']}",
            })

    def to_dict(self, clear_cache=True):
        return self.videos
