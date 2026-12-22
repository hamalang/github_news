import datetime as dt
import json
import re
import shlex
import subprocess
import tempfile
import unittest
from unittest.mock import patch
from pathlib import Path

from scripts.update_data import DEFAULT_NEWS_IMAGE, FEED_USER_AGENTS, NEWS_FEEDS, NEWS_IMAGES, OPENAI_PUBLICATION_INDEX, article_image_manifest, news_items, prune_report_archive, select_news_items


class ReportArchiveTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.reports = Path(directory.name)

    def write_report(self, timestamp, directory=None):
        path = (directory or self.reports) / timestamp.strftime('%Y-%m-%dT%H-%M-%SZ.json')
        generated_at = timestamp.isoformat().replace('+00:00', 'Z')
        path.write_text(json.dumps({'generated_at': generated_at}), encoding='utf-8')
        return path

    def test_seven_day_cutoff_is_inclusive_and_sorted_in_utc(self):
        for hour in (0, 8):
            with self.subTest(hour=hour):
                reports = self.reports / str(hour)
                reports.mkdir()
                generated = dt.datetime(2026, 12, 19, hour, tzinfo=dt.timezone.utc)
                cutoff = generated - dt.timedelta(days=7)
                expired = self.write_report(cutoff - dt.timedelta(seconds=1), reports)
                boundary = self.write_report(cutoff, reports)
                recent = self.write_report(cutoff + dt.timedelta(seconds=1), reports)
                latest = self.write_report(generated, reports)

                index = prune_report_archive(reports, generated)

                self.assertFalse(expired.exists())
                self.assertTrue(boundary.exists())
                self.assertTrue(recent.exists())
                self.assertTrue(latest.exists())
                self.assertEqual([entry['file'] for entry in index], [latest.name, recent.name, boundary.name])
                for entry in index:
                    snapshot = json.loads((reports / entry['file']).read_text(encoding='utf-8'))
                    self.assertEqual(entry['generated_at'], snapshot['generated_at'])
                    self.assertEqual(entry['label'], '小时趋势报告')

    def test_recent_reports_are_not_limited_to_168_files(self):
        generated = dt.datetime(2026, 12, 19, tzinfo=dt.timezone.utc)
        snapshots = [self.write_report(generated - dt.timedelta(minutes=minute)) for minute in range(170)]

        index = prune_report_archive(self.reports, generated)

        self.assertEqual(len(index), 170)
        self.assertEqual([entry['file'] for entry in index], [path.name for path in snapshots])
        self.assertTrue(all(path.exists() for path in snapshots))

    def test_all_expired_reports_are_removed_without_deleting_other_files(self):
        generated = dt.datetime(2026, 12, 19, tzinfo=dt.timezone.utc)
        expired = self.write_report(generated - dt.timedelta(days=8))
        other_file = self.reports / 'README.md'
        other_file.write_text('Archive notes', encoding='utf-8')

        index = prune_report_archive(self.reports, generated)

        self.assertEqual(index, [])
        self.assertFalse(expired.exists())
        self.assertEqual(other_file.read_text(encoding='utf-8'), 'Archive notes')

    def test_workflow_stages_expired_report_deletions(self):
        repository = self.reports
        reports = repository / 'data' / 'reports'
        reports.mkdir(parents=True)
        generated = dt.datetime(2026, 12, 19, tzinfo=dt.timezone.utc)
        expired = self.write_report(generated - dt.timedelta(days=8), reports)
        self.write_report(generated - dt.timedelta(days=7), reports)
        latest_path = repository / 'data' / 'latest.json'
        image_manifest_path = repository / 'data' / 'article-images.json'
        index_path = repository / 'data' / 'reports-index.json'
        latest_path.write_text('{}\n', encoding='utf-8')
        image_manifest_path.write_text('{}\n', encoding='utf-8')
        index_path.write_text('{}\n', encoding='utf-8')

        def git(*args):
            return subprocess.run(['git', *args], cwd=repository, check=True, capture_output=True, text=True).stdout

        git('init', '-q')
        git('add', '.')
        git('-c', 'user.name=Archive Test', '-c', 'user.email=archive-test@example.invalid',
            '-c', 'commit.gpgsign=false', 'commit', '-qm', 'Initial archive fixture')

        latest = self.write_report(generated, reports)
        retained = prune_report_archive(reports, generated)
        latest_path.write_text(latest.read_text(encoding='utf-8'), encoding='utf-8')
        index_path.write_text(json.dumps({'latest_file': latest.name, 'reports': retained}), encoding='utf-8')
        workflow = Path(__file__).resolve().parents[1] / '.github' / 'workflows' / 'hourly-report.yml'
        staging_command = next(line.strip() for line in workflow.read_text(encoding='utf-8').splitlines()
                               if line.strip().startswith('git add '))
        subprocess.run(shlex.split(staging_command), cwd=repository, check=True, capture_output=True, text=True)

        staged = git('diff', '--cached', '--name-status').splitlines()
        self.assertIn('D\t' + expired.relative_to(repository).as_posix(), staged)
        self.assertIn('A\t' + latest.relative_to(repository).as_posix(), staged)
        self.assertIn('M\tdata/latest.json', staged)
        self.assertIn('M\tdata/reports-index.json', staged)
        self.assertEqual(git('diff', '--name-only'), '')

    def test_atom_news_feed_entries_are_supported(self):
        cases = (
            ('published', '2026-12-19T08:00:00Z', '2026-12-19T08:00:00Z'),
            ('published', '2026-12-18T23:30:00-05:00', '2026-12-19T04:30:00Z'),
            ('published', '2026-12-19T09:00:00.125+01:00', '2026-12-19T08:00:00Z'),
            ('updated', '2026-12-19T08:00:00Z', '2026-12-19T08:00:00Z'),
        )
        for field, timestamp, expected in cases:
            with self.subTest(field=field, timestamp=timestamp):
                atom = f'''<?xml version="1.0" encoding="utf-8"?>
                <feed xmlns="http://www.w3.org/2005/Atom">
                  <entry>
                    <title>Atom release note</title>
                    <link href="https://github.blog/atom-release" />
                    <{field}>{timestamp}</{field}>
                    <summary><![CDATA[<p>Short <strong>summary</strong>.</p>]]></summary>
                  </entry>
                </feed>'''

                with patch('scripts.update_data.text', side_effect=[atom, '', '', '', '', '']):
                    items = news_items([])

                self.assertEqual(len(items), 1)
                self.assertEqual(items[0]['title'], 'Atom release note')
                self.assertEqual(items[0]['url'], 'https://github.blog/atom-release')
                self.assertEqual(items[0]['published_at'], expected)
                self.assertEqual(items[0]['summary'], 'Short summary.')

    def test_atom_news_links_to_the_article_before_feed_or_attachment(self):
        for attributes in ('rel="alternate" type="text/html"',
                           'rel="alternate" type="application/xhtml+xml"',
                           'type="text/html"', ''):
            with self.subTest(attributes=attributes):
                atom = f'''<feed xmlns="http://www.w3.org/2005/Atom">
                  <entry>
                    <title>Article with multiple links</title>
                    <link rel="self" href="https://github.blog/feed/entry.xml" />
                    <link rel="enclosure" href="https://github.blog/attachment.mp3" />
                    <link rel="alternate" type="application/atom+xml"
                          href="https://github.blog/entry.atom" />
                    <link {attributes} href="https://github.blog/article" />
                    <published>Sat, 19 Dec 2026 08:00:00 GMT</published>
                  </entry>
                </feed>'''

                with patch('scripts.update_data.text', side_effect=[atom, '', '', '', '', '']):
                    items = news_items([])

                self.assertEqual(len(items), 1)
                self.assertEqual(items[0]['url'], 'https://github.blog/article')

    def test_rss_news_keeps_email_dates_and_skips_invalid_entries(self):
        rss = '''<rss version="2.0"><channel>
          <item>
            <title>RSS release note</title>
            <link>https://github.blog/rss-release</link>
            <pubDate>Sat, 19 Dec 2026 03:00:00 -0500</pubDate>
            <description><![CDATA[<p>RSS <strong>summary</strong>.</p>]]></description>
          </item>
          <item>
            <title>Invalid date</title>
            <link>https://github.blog/invalid</link>
            <pubDate>not a timestamp</pubDate>
          </item>
        </channel></rss>'''

        with patch('scripts.update_data.text', side_effect=[rss, '', '', '', '', '']):
            items = news_items([])

        self.assertEqual(len(items), 1)
        self.assertEqual(items[0]['url'], 'https://github.blog/rss-release')
        self.assertEqual(items[0]['published_at'], '2026-12-19T08:00:00Z')
        self.assertEqual(items[0]['summary'], 'RSS summary.')

    def test_official_openai_feed_is_included_and_illustrated_articles_are_mapped(self):
        self.assertIn(('OpenAI', 'https://openai.com/news/rss.xml'), NEWS_FEEDS)
        openai_feed = """<rss version="2.0"><channel>
          <item>
            <title>Introducing OpenAI Voyager</title>
            <link>https://openai.com/index/voyager</link>
            <pubDate>Mon, 21 Dec 2026 14:00:00 GMT</pubDate>
            <description>A new partner research program.</description>
          </item>
        </channel></rss>"""

        with patch('scripts.update_data.text', side_effect=['', '', openai_feed, '', '', '']):
            items = news_items([])

        self.assertEqual(len(items), 1)
        self.assertEqual(items[0]['source'], 'OpenAI')
        self.assertEqual(items[0]['image'], NEWS_IMAGES['https://openai.com/index/voyager'])

    def test_issue_timeline_changelog_uses_its_local_illustration(self):
        url = 'https://blog.github.com/changelog/2026-12-21-issue-timeline-preview-on-by-default-and-draft-issue-status/'
        changelog_feed = f"""<rss version="2.0"><channel>
          <item><title>Issue timeline preview on by default and draft issue status</title>
            <link>{url}</link><pubDate>Mon, 21 Dec 2026 18:07:50 GMT</pubDate>
            <description>Focused issue timeline and draft issue status.</description>
          </item></channel></rss>"""

        with patch('scripts.update_data.text', side_effect=['', changelog_feed, '', '', '', '']):
            items = news_items([])

        self.assertEqual(items[0]['url'], url)
        self.assertEqual(items[0]['image'], NEWS_IMAGES[url])
        self.assertTrue((Path(__file__).resolve().parents[1] / items[0]['image']).is_file())

    def test_new_changelog_items_keep_article_images_with_or_without_trailing_slash(self):
        url = 'https://blog.github.com/changelog/2026-12-21-claude-opus-5-6-and-claude-sonnet-5-6-in-github-copilot/'
        changelog_feed = f'''<rss version="2.0"><channel><item>
          <title>Claude Opus 5.6 and Claude Sonnet 5.6 in GitHub Copilot</title>
          <link>{url}</link><pubDate>Mon, 21 Dec 2026 22:00:36 GMT</pubDate>
          <description>Two new generally available models and Opus data retention conditions.</description>
        </item></channel></rss>'''

        with patch('scripts.update_data.text', side_effect=['', changelog_feed, '', '', '', '']):
            items = news_items([])

        self.assertEqual(len(items), 1)
        self.assertEqual(items[0]['image'], NEWS_IMAGES[url])
        self.assertEqual(items[0]['published_at'], '2026-12-21T22:00:36Z')
        self.assertTrue((Path(__file__).resolve().parents[1] / items[0]['image']).is_file())

    def test_unity_pipeline_release_uses_local_illustration(self):
        url = 'https://discussions.unity.com/t/unity-pipeline-1-2-0-is-out/1744535'
        feed_url = 'https://discussions.unity.com/c/unity-editor/product-update/205.rss'
        self.assertIn(('Unity Editor', feed_url), NEWS_FEEDS)
        unity_feed = f"""<rss version="2.0"><channel>
          <item><title>Unity Pipeline 1.2.0 is out</title>
            <link>{url}</link><pubDate>Mon, 21 Dec 2026 17:27:23 GMT</pubDate>
            <description>New runtime simulate_pointer, Game view details, and build activate_profile.</description>
          </item></channel></rss>"""

        with patch('scripts.update_data.text', side_effect=['', '', '', unity_feed, '', '']) as fetch:
            items = news_items([])

        self.assertEqual(fetch.call_args_list[3].args, (feed_url, FEED_USER_AGENTS['Unity Editor']))
        self.assertEqual(fetch.call_args_list[-1].args, (OPENAI_PUBLICATION_INDEX,))
        self.assertEqual(items[0]['source'], 'Unity Editor')
        self.assertEqual(items[0]['url'], url)
        self.assertEqual(items[0]['image'], NEWS_IMAGES[url])
        self.assertTrue((Path(__file__).resolve().parents[1] / items[0]['image']).is_file())

    def test_unity_official_feed_collects_new_posts_with_local_illustrations(self):
        zstd_url = 'https://discussions.unity.com/t/introducing-zstandard-compression-for-windows-players/1744522'
        atg_url = 'https://discussions.unity.com/t/advanced-text-generator-in-textmesh-pro/1744544'
        feed_url = 'https://discussions.unity.com/tag/official.rss'
        self.assertIn(('Unity Official', feed_url), NEWS_FEEDS)
        unity_feed = f"""<rss version="2.0"><channel>
          <item><title>Introducing Zstandard Compression for Windows Players</title>
            <link>{zstd_url}</link><pubDate>Mon, 21 Dec 2026 13:56:52 GMT</pubDate>
            <description>Zstandard compression for Windows players.</description>
          </item>
          <item><title>Advanced Text Generator in TextMesh Pro</title>
            <link>{atg_url}</link><pubDate>Mon, 21 Dec 2026 19:51:17 GMT</pubDate>
            <description>Experimental right-to-left and complex script support.</description>
          </item></channel></rss>"""

        with patch('scripts.update_data.text', side_effect=['', '', '', '', unity_feed, '']) as fetch:
            items = news_items([])

        self.assertEqual(fetch.call_args_list[4].args, (feed_url, FEED_USER_AGENTS['Unity Official']))
        self.assertEqual(fetch.call_args_list[-1].args, (OPENAI_PUBLICATION_INDEX,))
        self.assertEqual({item['source'] for item in items}, {'Unity Official'})
        self.assertEqual({item['url'] for item in items}, {zstd_url, atg_url})
        for item in items:
            self.assertEqual(item['image'], NEWS_IMAGES[item['url']])
            self.assertTrue((Path(__file__).resolve().parents[1] / item['image']).is_file())

    def test_openai_publication_index_adds_dated_system_card_missing_from_rss(self):
        url = 'https://deploymentsafety.openai.com/gpt-ada'
        publication_index = '''<main><a href="https://deploymentsafety.openai.com/gpt-ada"
          aria-label="Addendum to GPT-6.3 Astra System Card: GPT-Ada - Publication - Dec 21, 2026">
          <div>Addendum to GPT-Ada</div><time datetime="2026-12-21">Dec 21, 2026</time></a></main>'''
        openai_feed = '''<rss version="2.0"><channel><item>
          <title>Introducing OpenAI Voyager</title><link>https://openai.com/index/voyager</link>
          <pubDate>Mon, 21 Dec 2026 14:00:00 GMT</pubDate></item></channel></rss>'''

        with patch('scripts.update_data.text', side_effect=['', '', openai_feed, '', '', publication_index]):
            items = news_items([])

        self.assertEqual(items[0]['url'], url)
        self.assertEqual(items[0]['published_at'], '2026-12-21')
        self.assertEqual(items[0]['source'], 'OpenAI')
        self.assertEqual(items[0]['image'], NEWS_IMAGES[url])
        self.assertEqual(items[0]['title'], 'Addendum to GPT-6.3 Astra System Card: GPT-Ada')

    def test_date_only_news_sorts_before_timed_items_on_the_same_day(self):
        selected = select_news_items([
            {'source': 'OpenAI', 'url': 'https://openai.com/index/voyager', 'published_at': '2026-12-21T14:00:00Z'},
            {'source': 'OpenAI', 'url': 'https://deploymentsafety.openai.com/gpt-ada', 'published_at': '2026-12-21'},
        ])

        self.assertEqual(selected[0]['url'], 'https://deploymentsafety.openai.com/gpt-ada')

    def test_unmapped_official_news_gets_a_local_fallback_image(self):
        rss = '''<rss version="2.0"><channel><item>
          <title>New official release</title><link>https://github.blog/new-release</link>
          <pubDate>Mon, 21 Dec 2026 19:00:00 GMT</pubDate>
        </item></channel></rss>'''

        with patch('scripts.update_data.text', side_effect=[rss, '', '', '', '', '']):
            items = news_items([])

        self.assertEqual(items[0]['image'], DEFAULT_NEWS_IMAGE)
        self.assertTrue((Path(__file__).resolve().parents[1] / DEFAULT_NEWS_IMAGE).is_file())

    def test_daily_research_has_source_linked_stories_and_local_art(self):
        root = Path(__file__).resolve().parents[1]
        index = json.loads((root / 'data' / 'daily-research-index.json').read_text(encoding='utf-8'))
        editions = index['editions']
        self.assertTrue(editions)
        self.assertEqual(editions, sorted(set(editions), reverse=True))
        self.assertEqual({f'daily-research-{day}.json' for day in editions},
                         {path.name for path in (root / 'data').glob('daily-research-????-??-??.json')})
        for day in editions:
            with self.subTest(date=day):
                self.assertEqual(dt.date.fromisoformat(day).isoformat(), day)
                payload = json.loads((root / 'data' / f'daily-research-{day}.json').read_text(encoding='utf-8'))
                self.assertEqual(payload['date'], day)
                self.assertEqual(payload['timezone'], 'UTC')
                checked_at = dt.datetime.fromisoformat(payload['checked_at'].replace('Z', '+00:00'))
                self.assertEqual(checked_at.date().isoformat(), day)
                for field in ('title', 'subtitle', 'coverage_note', 'thesis', 'checks', 'stories'):
                    self.assertTrue(payload[field], field)
                stories = payload['stories']
                self.assertEqual(len({story['document'] for story in stories}), len(stories))
                for story in stories:
                    self.assertLessEqual(story['published_at'][:10], day)
                    self.assertEqual(Path(story['document']).name, story['document'])
                    self.assertTrue(story['document'].endswith('.md'))
                    self.assertTrue(story['url'].startswith(('https://blog.github.com/', 'https://openai.com/', 'https://deploymentsafety.openai.com/', 'https://discussions.unity.com/', 'https://docs.unity.com/', 'https://www.anthropic.com/', 'https://apnews.com/', 'https://www.micro1.ai/', 'https://research.jfrog.com/', 'https://github.com/anthropics/claude-code/releases/', 'https://www.axios.com/', 'https://www.theatlantic.com/', 'https://www.group-ib.com/')))
                    self.assertTrue((root / story['image']).is_file())
                    article = root / 'content' / 'daily-research' / day / story['document']
                    self.assertTrue(article.is_file())
                    body = article.read_text(encoding='utf-8')
                    self.assertIn(story['url'], body)
                    self.assertIn(story['image'], body)

    def test_article_image_manifest_matches_all_deep_dives(self):
        root = Path(__file__).resolve().parents[1]
        config = json.loads((root / 'data' / 'projects.json').read_text(encoding='utf-8'))
        projects = [project for category in config['categories'] for project in category['projects']]
        manifest = json.loads((root / 'data' / 'article-images.json').read_text(encoding='utf-8'))

        self.assertEqual(manifest, article_image_manifest(projects))
        self.assertEqual(len(manifest), 20)
        self.assertTrue(all((root / image).is_file() for image in manifest.values()))

    def test_every_deep_dive_and_daily_research_article_has_a_local_image(self):
        root = Path(__file__).resolve().parents[1]
        deep_dives = sorted((root / 'content' / 'deep-dives').glob('*.md'))
        research = sorted((root / 'content' / 'daily-research').rglob('*.md'))
        articles = deep_dives + research

        self.assertEqual(len(deep_dives), 20)
        self.assertGreater(len(research), 0)
        for article in articles:
            body = article.read_text(encoding='utf-8')
            image_paths = re.findall(r'!\[[^\]]*\]\(([^)\s]+)', body)
            with self.subTest(article=article.relative_to(root)):
                self.assertTrue(image_paths, 'article has no Markdown image')
                for image_path in image_paths:
                    self.assertFalse(image_path.startswith(('http://', 'https://')))
                    self.assertTrue((root / image_path).is_file(), image_path)

    def test_news_selection_keeps_each_available_source(self):
        items = [
            {'source': 'GitHub Changelog', 'url': f'https://example.invalid/change-{index}', 'published_at': f'2026-12-19T08:{index:02d}:00Z'}
            for index in range(8, 0, -1)
        ] + [
            {'source': 'GitHub Blog', 'url': 'https://example.invalid/blog', 'published_at': '2026-12-18T23:00:00Z'}
        ]

        selected = select_news_items(items)

        self.assertEqual(len(selected), 8)
        self.assertEqual({item['source'] for item in selected}, {'GitHub Blog', 'GitHub Changelog'})
        self.assertEqual(selected[0]['published_at'], '2026-12-19T08:08:00Z')
        self.assertEqual(selected[-1]['source'], 'GitHub Blog')

    def test_news_selection_deduplicates_articles_across_sources(self):
        items = [
            {'source': 'GitHub Changelog', 'url': 'https://example.invalid/shared', 'published_at': '2026-12-19T09:00:00Z'},
            {'source': 'GitHub Blog', 'url': 'https://example.invalid/shared', 'published_at': '2026-12-19T08:00:00Z'},
            {'source': 'GitHub Blog', 'url': 'https://example.invalid/blog', 'published_at': '2026-12-19T07:00:00Z'},
            {'source': 'GitHub Changelog', 'url': 'https://example.invalid/change', 'published_at': '2026-12-19T06:00:00Z'},
        ]

        selected = select_news_items(items)

        self.assertEqual([item['url'] for item in selected], [
            'https://example.invalid/shared',
            'https://example.invalid/blog',
            'https://example.invalid/change',
        ])
        self.assertEqual(len({item['url'] for item in selected}), len(selected))


if __name__ == '__main__':
    unittest.main()
