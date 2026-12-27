"""Give the generated pages their own search metadata, and turn the redirects into real ones.

- The blog plugin makes the blog index, archive and category pages. They have no front matter, so
  without this hook they all share the site description, and some share a title.
- The redirects plugin writes HTML pages that redirect in the browser. Cloudflare Pages reads
  _redirects and answers with a 301 first. The HTML pages stay, for the local preview.
- MkDocs gives every page the date of the build in the sitemap. The date of the last commit that
  changed the page replaces it.
"""

import os
import re
import subprocess
from functools import lru_cache

from mkdocs.plugins import event_priority

REPOSITORY = 'https://github.com/MahoCommerce/mahocommerce.com.git'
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


def _git(directory, *arguments):
    return subprocess.run(['git', '-C', directory, *arguments], capture_output=True, text=True, check=True).stdout


@lru_cache
def _repository(directory):
    try:
        return os.path.realpath(_git(directory, 'rev-parse', '--show-toplevel').strip())
    except (OSError, subprocess.CalledProcessError):
        return None


def on_config(config):
    """Get the full history on Cloudflare Pages, which makes a shallow clone of this repository."""
    directory = os.path.dirname(config.config_file_path)
    if os.environ.get('CF_PAGES') != '1':
        return
    try:
        if _git(directory, 'rev-parse', '--is-shallow-repository').strip() == 'true':
            commit = _git(directory, 'rev-parse', 'HEAD').strip()
            _git(directory, 'fetch', '--quiet', '--unshallow', REPOSITORY, commit)
    except (OSError, subprocess.CalledProcessError) as error:
        # The site is correct without the dates, so this does not stop the build.
        print(f'The sitemap has no dates for the pages of this repository: {error}')


# The cache makes the rebuilds of mkdocs serve fast.
@lru_cache
def _commit_dates(repository):
    """Return {path: date of the last commit} for the Markdown files, or {} without the full history."""
    try:
        # The oldest commit of a shallow clone seems to add every file, so its date is false.
        if _git(repository, 'rev-parse', '--is-shallow-repository').strip() == 'true':
            return {}
        # Without --no-renames, git downloads the old contents of the files in the Maho clone.
        log = _git(repository, 'log', '--no-renames', '--format=@%cs', '--name-only', '--', '*.md')
    except (OSError, subprocess.CalledProcessError):
        return {}

    dates, date = {}, ''
    for line in log.splitlines():
        if line.startswith('@'):
            date = line[1:]
        elif line:
            dates.setdefault(line, date)
    return dates


def _commit_date(path):
    repository = _repository(os.path.dirname(path))
    if repository is None:
        return ''
    return _commit_dates(repository).get(os.path.relpath(os.path.realpath(path), repository), '')


def on_env(env, config, files):
    for file in files.documentation_pages():
        if file.page is None:
            continue
        # A blog listing changes with its posts, not with a file. No date is better than a false one.
        generated = BLOG_VIEW.fullmatch(file.page.url) or not file.abs_src_path
        date = '' if generated else _commit_date(file.abs_src_path)
        # MkDocs stops when no page has a date, so the homepage can fall back to the date of the build.
        if date or not file.page.is_homepage:
            file.page.update_date = date
    return env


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
