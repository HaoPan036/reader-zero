"""Locate a README or extract a repeatable reading sample, without editing the project."""
import argparse
import hashlib
import re
import sys
from pathlib import Path


README_NAMES = {'readme', 'readme.md', 'readme.markdown', 'readme.rst', 'readme.txt',
                'readme.org', 'readme.adoc', 'readme.asciidoc', 'readme.rdoc', 'readme.textile'}


def locate(target: Path, github: bool) -> Path:
    if target.is_file():
        return target
    if not target.is_dir():
        raise ValueError(f'找不到目录或文件 {target}')
    # GitHub's repository landing page can differ from the working directory's README.
    folders = [target / '.github', target, target / 'docs'] if github else [target]
    for folder in folders:
        if folder.is_symlink():
            raise ValueError(f'目录是符号链接，请核对实际位置 {folder}')
        if not folder.is_dir():
            continue
        matches = sorted(p for p in folder.iterdir() if p.name.lower() in README_NAMES
                         and (p.is_symlink() or p.is_file()))
        if not matches:
            continue
        if len(matches) > 1:
            raise ValueError('有多个候选，请指定文件\n' + '\n'.join(map(str, matches)))
        if matches[0].is_symlink():
            raise ValueError(f'候选是符号链接，请核对实际位置 {matches[0]}')
        return matches[0]
    raise ValueError('未找到常规 README。译本或其他文件名请直接指定路径。')


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('target', type=Path, help='项目目录或指定文件')
    parser.add_argument('--github', action='store_true', help='按 .github、根目录、docs 顺序查找')
    parser.add_argument('--expect-sha256', metavar='SHA256', help='全文版本与上次取样一致时才输出')
    view = parser.add_mutually_exclusive_group()
    view.add_argument('--lines', type=int, help='只输出开头的 N 行源码')
    view.add_argument('--full', action='store_true', help='输出全文')
    args = parser.parse_args()
    if args.lines is not None and args.lines < 1:
        parser.error('行数必须为正数')
    if args.expect_sha256 is not None:
        if not args.full and args.lines is None:
            parser.error('--expect-sha256 须与 --full 或 --lines 一起使用')
        if not re.fullmatch('[0-9a-fA-F]{64}', args.expect_sha256):
            parser.error('请提供完整的 SHA-256 摘要')
    try:
        path = locate(args.target, args.github)
        if not args.full and args.lines is None:
            print(path)
            return
        data = path.read_bytes()
        digest = hashlib.sha256(data).hexdigest()
        if args.expect_sha256 and digest != args.expect_sha256.lower():
            parser.error('文档版本已变，请从同一稿重新取样')
        body = data.decode('utf-8-sig')
        if args.lines is not None:
            body = ''.join(body.splitlines(keepends=True)[:args.lines])
        print(f'{digest}  {path}', file=sys.stderr)
        sys.stdout.write(body)
    except (OSError, ValueError) as error:
        parser.error(str(error))


if __name__ == '__main__':
    main()
