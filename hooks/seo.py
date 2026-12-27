"""Give the generated pages their own search metadata, and turn the redirects into real ones.

- The blog plugin makes the blog index, archive and category pages. They have no front matter, so
  without this hook they all share the site description, and some share a title.
- The redirects plugin writes HTML pages that redirect in the browser. Cloudflare Pages reads
  _redirects and answers with a 301 first. The HTML pages stay, for the local preview.
"""

import os
import re

from mkdocs.plugins import event_priority

BLOG_VIEW = re.compile(r'blog/(?:(archive|category)/([^/]+)/)?(?:page/(\d+)/)?')


# Before the social plugin, which copies the description to the social card.
@event_priority(100)
def on_page_markdown(markdown, page, config, files):
    match = BLOG_VIEW.fullmatch(page.url)
    if not match:
        return markdown

    kind, slug, number = match.groups()
    heading = re.search(r'^# (.+)$', markdown, re.MULTILINE)
    name = heading.group(1).strip() if heading else slug
    if kind == 'archive':
        title = f'Blog archive {slug}'
        description = f'All the posts of the Maho blog from {slug}: releases, new features, events and news of the open source ecommerce platform.'
    elif kind == 'category':
        title = f'{name} - Blog'
        description = f'Posts of the Maho blog in the category {name}, from the team behind the open source ecommerce platform.'
    else:
        title = 'Blog'
        description = 'Release announcements, new features, engineering notes and news from the team behind Maho, the open source, self-hosted ecommerce platform.'
    if number:
        title += f' - Page {number}'
        description += f' Page {number}.'

    # The theme does not escape these values, so they must not contain double quotes.
    page.meta['seo_title'] = title
    page.meta['description'] = description
    return markdown


def _path(uri):
    path, _, anchor = uri.partition('#')
    path = re.sub(r'(^|/)index\.md$', r'\1', path)
    path = re.sub(r'\.md$', '/', path)
    return f'/{path}' + (f'#{anchor}' if anchor else '')


def on_post_build(config):
    lines = []
    for old, new in config.plugins['redirects'].config['redirect_maps'].items():
        source, target = _path(old), new if '://' in new else _path(new)
        # A rule matches one exact path, so the URL without the slash needs its own rule.
        lines += [f'{source} {target} 301', f'{source.rstrip("/")} {target} 301']
    with open(os.path.join(config.site_dir, '_redirects'), 'w', encoding='utf-8') as file:
        file.write('\n'.join(lines) + '\n')
