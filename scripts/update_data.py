#!/usr/bin/env python3
import datetime as dt, email.utils, html as html_lib, json, os, re, sys, urllib.error, urllib.request
from html.parser import HTMLParser
from urllib.parse import urljoin, urlparse
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'data'
REPORTS = DATA / 'reports'
UA = 'github-news-radar/1.0'
NEWS_FEEDS = (
    ('GitHub Blog', 'https://github.blog/feed/'),
    ('GitHub Changelog', 'https://github.blog/changelog/feed/'),
    ('OpenAI', 'https://openai.com/news/rss.xml'),
    ('Unity Editor', 'https://discussions.unity.com/c/unity-editor/product-update/205.rss'),
    ('Unity Official', 'https://discussions.unity.com/tag/official.rss'),
)
OPENAI_PUBLICATION_INDEX = 'https://openai.com/research/index/publication/'
DEFAULT_NEWS_IMAGE = 'assets/article-images/news-official-release.svg'
FEED_USER_AGENTS = {
    'Unity Editor': 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/131 Safari/537.36',
    'Unity Official': 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/131 Safari/537.36',
}
NEWS_IMAGES = {
    'https://blog.github.com/open-source/git/highlights-from-git-2-98/': 'assets/article-images/news-git-298.svg',
    'https://blog.github.com/ai-and-ml/github-copilot/these-are-the-copilot-skills-github-employees-use-every-day/': 'assets/article-images/news-copilot-skills.svg',
    'https://blog.github.com/changelog/2026-12-21-gpt-ada-is-now-in-private-preview-for-github-copilot/': 'assets/article-images/news-gpt-ada-preview.svg',
    'https://blog.github.com/changelog/2026-12-21-issue-timeline-preview-on-by-default-and-draft-issue-status/': 'assets/article-images/news-issue-timeline.svg',
    'https://blog.github.com/changelog/2026-12-21-new-webhook-event-for-sarif-processing-completion/': 'assets/article-images/news-sarif-webhook.svg',
    'https://blog.github.com/changelog/2026-12-21-claude-opus-5-6-and-claude-sonnet-5-6-in-github-copilot/': 'assets/article-images/news-claude-copilot-56.svg',
    'https://blog.github.com/changelog/2026-12-21-email-notification-fixes-on-github-com/': 'assets/article-images/news-github-email.svg',
    'https://openai.com/index/voyager': 'assets/article-images/news-voyager.svg',
    'https://openai.com/index/gpt-ada-physics': 'assets/article-images/news-physics.svg',
    'https://openai.com/index/next-generation-game-development': 'assets/article-images/news-game-development.svg',
    'https://discussions.unity.com/t/unity-pipeline-1-2-0-is-out/1744535': 'assets/article-images/news-unity-pipeline.svg',
    'https://discussions.unity.com/t/introducing-zstandard-compression-for-windows-players/1744522': 'assets/article-images/news-zstandard-windows.svg',
    'https://discussions.unity.com/t/advanced-text-generator-in-textmesh-pro/1744544': 'assets/article-images/news-textmeshpro-atg.svg',
    'https://deploymentsafety.openai.com/gpt-ada': 'assets/article-images/news-gpt-ada-system-card.svg',
}

class OpenAIPublicationIndexParser(HTMLParser):
    """Read dated publication cards that OpenAI does not include in its RSS feed."""
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.current = None
        self.pending_published_at = ''
        self.entries = []

    def handle_starttag(self, tag, attrs):
        attributes = dict(attrs)
        if tag == 'a' and self.current is None:
            label = attributes.get('aria-label', '')
            marker = ' - Publication - '
            href = attributes.get('href', '')
            if marker not in label or not href:
                if ' - ' in label:
                    self.pending_published_at = ''
                return
            title = label.split(marker, 1)[0].strip()
            url = urljoin('https://openai.com', href).rstrip('/')
            hostname = urlparse(url).hostname or ''
            if title and (hostname == 'openai.com' or hostname.endswith('.openai.com')):
                self.current = {
                    'title': title,
                    'url': url,
                    'published_at': self.pending_published_at,
                }
            self.pending_published_at = ''
        elif tag == 'time' and self.current is not None:
            self.current['published_at'] = attributes.get('datetime', '')
        elif tag == 'time':
            self.pending_published_at = attributes.get('datetime', '')

    def handle_endtag(self, tag):
        if tag == 'a' and self.current is not None:
            if self.current.get('title') and self.current.get('published_at'):
                self.entries.append(self.current)
            self.current = None

def api(url, token=None):
    headers = {'Accept': 'application/vnd.github+json', 'User-Agent': UA}
    if token: headers['Authorization'] = 'Bearer ' + token
    try:
        with urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=25) as r:
            return json.loads(r.read().decode('utf-8'))
    except (urllib.error.HTTPError, urllib.error.URLError, TimeoutError) as exc:
        print('warning:', url, exc, file=sys.stderr); return None

def text(url, user_agent=UA):
    try:
        with urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': user_agent}), timeout=25) as r:
            return r.read().decode('utf-8', errors='replace')
    except (urllib.error.HTTPError, urllib.error.URLError, TimeoutError) as exc:
        print('warning:', url, exc, file=sys.stderr); return ''

def trending(html):
    items = []
    for article in re.findall(r'<article class="Box-row">(.*?)</article>', html, re.S):
        match = re.search(r'<h2.*?<a[^>]+href="/([^\"]+)"', article, re.S)
        if not match: continue
        stars = re.search(r'([\d,]+) stars this week', article)
        lang = re.search(r'itemprop="programmingLanguage">([^<]+)', article)
        items.append({'repo':match.group(1).strip(),'stars_this_week':int((stars.group(1) if stars else '0').replace(',','')),'language':lang.group(1).strip() if lang else ''})
    return items

def clean_markup(value, limit=240):
    value = html_lib.unescape(value or '')
    value = re.sub(r'<[^>]+>', ' ', value)
    value = re.sub(r'\s+', ' ', value).strip()
    value = re.sub(r'\s+([,.;:!?%。，；：！？、])', r'\1', value)
    if len(value) > limit:
        return value[:limit - 1].rstrip() + '…'
    return value

def parse_feed_date(value):
    if not value:
        return ''
    try:
        iso_value = value.strip()
        if iso_value.endswith(('Z', 'z')):
            iso_value = iso_value[:-1] + '+00:00'
        try:
            parsed = dt.datetime.fromisoformat(iso_value)
        except ValueError:
            parsed = email.utils.parsedate_to_datetime(value)
        if parsed.tzinfo is None:
            parsed = parsed.replace(tzinfo=dt.timezone.utc)
        return parsed.astimezone(dt.timezone.utc).replace(microsecond=0).isoformat().replace('+00:00', 'Z')
    except (TypeError, ValueError, OverflowError):
        return ''

def local_name(tag):
    return tag.rsplit('}', 1)[-1]

def child_value(element, names):
    for name in names:
        for child in list(element):
            if local_name(child.tag) == name:
                return ''.join(child.itertext()).strip()
    return ''

def child_link(element):
    links = []
    for child in list(element):
        if local_name(child.tag) != 'link':
            continue
        href = (child.attrib.get('href') or '').strip()
        if not href:
            href = ''.join(child.itertext()).strip()
        if href:
            links.append((child, href))
    if not links:
        return ''

    def rank(link):
        element, _ = link
        relation = element.attrib.get('rel', 'alternate').strip().lower()
        media_type = element.attrib.get('type', '').strip().lower().split(';', 1)[0]
        if relation == 'alternate' and media_type in ('text/html', 'application/xhtml+xml'):
            return 0
        if relation == 'alternate' and not media_type:
            return 1
        if relation == 'alternate':
            return 2
        return 3

    return min(links, key=rank)[1]

def select_news_items(items, limit=8):
    """Keep the newest item from each source, then fill remaining slots by recency."""
    ordered = sorted(items, key=news_sort_key, reverse=True)
    selected = []
    selected_urls = set()
    for item in ordered:
        if item.get('url') in selected_urls:
            continue
        if item.get('source') in {entry.get('source') for entry in selected}:
            continue
        selected.append(item)
        selected_urls.add(item.get('url'))
        if len(selected) >= limit:
            break
    for item in ordered:
        if len(selected) >= limit:
            break
        if item.get('url') in selected_urls:
            continue
        selected.append(item)
        selected_urls.add(item.get('url'))
    return sorted(selected, key=news_sort_key, reverse=True)

def news_sort_key(item):
    """Sort by publication day, surfacing date-only items without inventing a time."""
    published_at = item.get('published_at', '')
    day = published_at[:10]
    has_time = len(published_at) > 10 and published_at[10:11] == 'T'
    return (day, 0 if has_time else 1, published_at[11:] if has_time else '')

def openai_publication_items(payload):
    parser = OpenAIPublicationIndexParser()
    parser.feed(payload)
    items = []
    for entry in parser.entries:
        raw_published_at = entry.get('published_at', '').strip()
        published_at = (
            raw_published_at
            if re.fullmatch(r'\d{4}-\d{2}-\d{2}', raw_published_at)
            else parse_feed_date(raw_published_at)
        )
        if not published_at:
            continue
        is_gpt_ada_card = entry['url'] == 'https://deploymentsafety.openai.com/gpt-ada'
        summary = (
            'OpenAI 的 GPT-Ada 系统卡补充材料，披露能力分层、安全评测与部署防护。'
            if is_gpt_ada_card else
            'OpenAI 官方出版物；打开原文查看研究方法、证据范围与限制。'
        )
        items.append({
            'source': 'OpenAI',
            'title': entry['title'],
            'summary': summary,
            'url': entry['url'],
            'published_at': published_at,
            'image': NEWS_IMAGES.get(entry['url'], DEFAULT_NEWS_IMAGE),
        })
    return items

def news_items(previous=None):
    items = []
    for source, feed_url in NEWS_FEEDS:
        payload = text(feed_url, FEED_USER_AGENTS.get(source, UA))
        if not payload:
            continue
        try:
            root = ET.fromstring(payload)
        except ET.ParseError as exc:
            print('warning: unable to parse news feed', feed_url, exc, file=sys.stderr)
            continue
        entries = root.findall('./channel/item')
        if not entries:
            entries = [node for node in root.iter() if local_name(node.tag) == 'entry']
        for item in entries:
            title = clean_markup(child_value(item, ('title',)), 180)
            link = child_link(item)
            published_at = parse_feed_date(child_value(item, ('pubDate', 'published', 'updated', 'date')))
            if not title or not link or not published_at:
                continue
            items.append({
                'source': source,
                'title': title,
                'summary': clean_markup(child_value(item, ('description', 'summary', 'content'))),
                'url': link,
                'published_at': published_at,
                'image': NEWS_IMAGES.get(link, NEWS_IMAGES.get(link.rstrip('/'), DEFAULT_NEWS_IMAGE)),
            })
    publication_index = text(OPENAI_PUBLICATION_INDEX)
    if publication_index:
        items.extend(openai_publication_items(publication_index))
    if items:
        return select_news_items(items)
    return (previous or [])[:8]

def build_analysis(projects, trends, news, generated, total_stars, stars_delta):
    tracked_momentum = sorted(
        (project for project in projects if project.get('weekly_stars', 0) > 0),
        key=lambda project: project['weekly_stars'],
        reverse=True,
    )
    if tracked_momentum:
        coverage = len({project['category_id'] for project in tracked_momentum})
        leader = tracked_momentum[0]
        momentum_text = (
            f"观察清单中有 {len(tracked_momentum)} 个项目进入 GitHub Trending 本周榜，"
            f"覆盖 {coverage} 个方向；{leader['repo']} 以周增 {leader['weekly_stars']:,} Stars 领跑。"
        )
    else:
        momentum_text = '本期观察清单中没有项目进入 GitHub Trending 本周榜。'

    if trends:
        board_leader = max(trends, key=lambda item: item['stars_this_week'])
        trending_text = (
            f"抓取到 {len(trends)} 个公开榜单条目；榜单周增最高的是 {board_leader['repo']}"
            f"（{board_leader['stars_this_week']:,} Stars）。"
        )
    else:
        trending_text = '本次无法读取 GitHub Trending 榜单。'

    today = generated.date().isoformat()
    today_news = [item for item in news if item.get('published_at', '')[:10] == today]
    if today_news:
        sources = '、'.join(sorted({item.get('source', '官方来源') for item in today_news}))
        news_text = f"{sources} 官方源今天（UTC）共收录 {len(today_news)} 条。"
    elif news:
        newest_news_date = max(item.get('published_at', '')[:10] for item in news)
        news_text = f"追踪的 GitHub、OpenAI 与 Unity 官方新闻源今天（UTC）暂无新文章；最新收录日期为 {newest_news_date}。"
    else:
        news_text = '当前没有可读取的 GitHub、OpenAI 或 Unity 官方新闻。'

    totals_text = (
        f"{len(projects)} 个观察项目累计 {total_stars:,} Stars，"
        f"较上一份快照变化 {stars_delta:+,}。"
    )
    return ''.join((momentum_text, trending_text, news_text, totals_text))

def validate_deep_dives(projects):
    failures = []
    source_headings = ('## 官方来源', '## 官方资料', '## 资料来源', '## 来源', '## 官方证据')
    usage_signals = ('## 使用方式', '## 主要使用方式', '## 实际使用方式', '## 快速开始', '## 安装与', '## 快速上手', '## 使用方式与快速开始', '## 安装和开始使用', '## 安装前提', '## 安装')
    image_pattern = re.compile(r'!\[([^]]+)\]\(([^)\s]+)(?:\s+["\'][^)]*["\'])?\)')
    for project in projects:
        path = ROOT / 'content' / 'deep-dives' / project['deep_dive']
        if not path.is_file():
            failures.append(f"{project['repo']}: missing {path.relative_to(ROOT)}")
            continue
        content = path.read_text(encoding='utf-8')
        if len(content) < 1800:
            failures.append(f"{project['repo']}: report is too short to be a deep dive")
        if '本页由 GitHub 公共元数据和官方 README 生成' in content:
            failures.append(f"{project['repo']}: generic fallback report must be replaced with researched analysis")
        if not any(signal in content for signal in usage_signals):
            failures.append(f"{project['repo']}: missing concrete usage or installation section")
        images = image_pattern.findall(content)
        if not images:
            failures.append(f"{project['repo']}: missing article image")
        for alt, image in images:
            if not alt.strip():
                failures.append(f"{project['repo']}: article image is missing alt text")
            image_path = (ROOT / image.lstrip('/')).resolve()
            try:
                image_path.relative_to(ROOT)
            except ValueError:
                failures.append(f"{project['repo']}: article image path escapes the repository: {image}")
            else:
                if not image_path.is_file():
                    failures.append(f"{project['repo']}: article image file does not exist: {image}")
        source_section = next((content.split(heading, 1)[1] for heading in source_headings if heading in content), '')
        if not source_section or source_section.count('http') < 2:
            failures.append(f"{project['repo']}: missing at least two official source links")
    if failures:
        raise SystemExit('Deep-dive validation failed: ' + ' | '.join(failures))

def article_image_path(project):
    """Return the first local image referenced by a project's deep-dive."""
    path = ROOT / 'content' / 'deep-dives' / project['deep_dive']
    image_pattern = re.compile(r'!\[[^]]*\]\(([^)\s]+)')
    match = image_pattern.search(path.read_text(encoding='utf-8'))
    return match.group(1) if match else ''

def article_image_manifest(projects):
    return {project['deep_dive']: article_image_path(project) for project in projects}

def prune_report_archive(reports_dir, generated):
    """Return a newest-first index after removing snapshots older than seven days."""
    cutoff = generated - dt.timedelta(days=7)
    retained = []
    for path in sorted(reports_dir.glob('*.json'), reverse=True):
        archived_at = dt.datetime.strptime(path.stem, '%Y-%m-%dT%H-%M-%SZ').replace(tzinfo=dt.timezone.utc)
        if archived_at < cutoff:
            path.unlink()
            continue
        snapshot = json.loads(path.read_text(encoding='utf-8'))
        retained.append({'file': path.name, 'generated_at': snapshot.get('generated_at'), 'label': '小时趋势报告'})
    return retained

def main():
    token=os.environ.get('GH_TOKEN') or os.environ.get('GITHUB_TOKEN')
    config=json.loads((DATA/'projects.json').read_text(encoding='utf-8')); categories=config['categories']; projects=[dict(p,category_id=c['id'],category_title=c['title']) for c in categories for p in c['projects']]
    validate_deep_dives(projects)
    previous_path=DATA/'latest.json'; previous=json.loads(previous_path.read_text(encoding='utf-8')) if previous_path.exists() else {}; oldmap={p.get('repo'):p for p in previous.get('projects',[])}
    generated=dt.datetime.now(dt.timezone.utc).replace(microsecond=0); result=[]
    for project in projects:
        repo=project['repo']; meta=api('https://api.github.com/repos/'+repo,token) or {}; old=oldmap.get(repo,{}); stars=int(meta.get('stargazers_count',old.get('stars',0)) or 0)
        enriched=dict(project); enriched.update({'name':meta.get('name') or repo.rsplit('/',1)[-1],'description':meta.get('description') or project.get('role',''),'language':meta.get('language') or '','stars':stars,'forks':int(meta.get('forks_count',old.get('forks',0)) or 0),'pushed_at':meta.get('pushed_at') or old.get('pushed_at',''),'updated_at':meta.get('updated_at') or old.get('updated_at',''),'license':((meta.get('license') or {}).get('spdx_id') or ''),'delta_stars':stars-int(old.get('stars',stars) or stars),'weekly_stars':old.get('weekly_stars',0),'image':article_image_path(project)})
        result.append(enriched)
    trends=trending(text('https://github.com/trending?since=weekly')); trendmap={x['repo']:x for x in trends}
    for project in result: project['weekly_stars']=trendmap.get(project['repo'],{}).get('stars_this_week',0)
    news = news_items(previous.get('news', []))
    total=sum(p['stars'] for p in result); delta=sum(p['delta_stars'] for p in result); now=generated.isoformat().replace('+00:00','Z')
    analysis = build_analysis(result, trends, news, generated, total, delta)
    report={'generated_at':now,'sequence':int(previous.get('sequence',0))+1,'analysis':analysis,'categories':categories,'projects':result,'weekly_trending':trends,'news':news,'source':{'api':'https://api.github.com','trending':'https://github.com/trending?since=weekly','news':[feed_url for _,feed_url in NEWS_FEEDS],'news_index':[OPENAI_PUBLICATION_INDEX]}}
    DATA.mkdir(exist_ok=True); REPORTS.mkdir(exist_ok=True); latest=generated.strftime('%Y-%m-%dT%H-%M-%SZ.json'); (DATA/'article-images.json').write_text(json.dumps(article_image_manifest(projects),ensure_ascii=False,indent=2)+'\n',encoding='utf-8'); (REPORTS/latest).write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8'); previous_path.write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    retained=prune_report_archive(REPORTS,generated)
    index={'latest_file':latest,'reports':retained}; (DATA/'reports-index.json').write_text(json.dumps(index,ensure_ascii=False,indent=2)+'\n',encoding='utf-8'); print(json.dumps({'latest':latest,'projects':len(result),'trending':len(trends),'stars_delta':delta,'retained_reports':len(retained)},ensure_ascii=False))

if __name__ == '__main__': main()
