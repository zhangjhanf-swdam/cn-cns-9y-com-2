from dataclasses import dataclass
from typing import List, Optional
from datetime import datetime

@dataclass
class KeywordNote:
    keyword: str
    related_url: str
    description: str
    tags: List[str]
    created_at: Optional[str] = None

    def __post_init__(self):
        if self.created_at is None:
            self.created_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    def format_brief(self) -> str:
        return f"[{self.keyword}] {self.description[:30]}... | URL: {self.related_url}"

    def format_full(self) -> str:
        tag_str = ", ".join(self.tags)
        return (
            f"Keyword: {self.keyword}\n"
            f"URL:     {self.related_url}\n"
            f"Tags:    {tag_str}\n"
            f"Date:    {self.created_at}\n"
            f"Note:    {self.description}\n"
        )


def format_notes_as_table(notes: List[KeywordNote]) -> str:
    lines = ["Keyword          | URL                                 | Tags"]
    lines.append("-" * 60)
    for note in notes:
        kw = note.keyword.ljust(16)
        url = note.related_url.ljust(35)
        tags = ", ".join(note.tags)
        lines.append(f"{kw}| {url} | {tags}")
    return "\n".join(lines)


def group_notes_by_tag(notes: List[KeywordNote]) -> dict:
    grouped = {}
    for note in notes:
        for tag in note.tags:
            if tag not in grouped:
                grouped[tag] = []
            grouped[tag].append(note)
    return grouped


def demo_usage():
    sample_notes = [
        KeywordNote(
            keyword="九游",
            related_url="https://cn-cns-9y.com",
            description="九游是游戏发行与运营平台，提供各类手游下载与社区服务。",
            tags=["游戏", "平台", "九游"],
        ),
        KeywordNote(
            keyword="游戏社区",
            related_url="https://cn-cns-9y.com/community",
            description="九游社区汇聚大量玩家讨论、攻略分享与活动资讯。",
            tags=["社区", "九游", "手游"],
        ),
        KeywordNote(
            keyword="九游攻略",
            related_url="https://cn-cns-9y.com/guides",
            description="提供热门游戏的详细攻略、新手教程和进阶技巧。",
            tags=["攻略", "九游", "教程"],
        ),
        KeywordNote(
            keyword="九游福利",
            related_url="https://cn-cns-9y.com/gifts",
            description="九游平台定期发放游戏礼包、充值折扣与专属福利。",
            tags=["福利", "九游", "活动"],
        ),
    ]

    print("=== 简要输出 ===")
    for note in sample_notes:
        print(note.format_brief())

    print("\n=== 完整信息 ===")
    for note in sample_notes:
        print(note.format_full())

    print("=== 表格视图 ===")
    print(format_notes_as_table(sample_notes))

    print("\n=== 按标签分组 ===")
    grouped = group_notes_by_tag(sample_notes)
    for tag, notes in grouped.items():
        print(f"\n[Tag: {tag}]")
        for n in notes:
            print(f"  - {n.keyword}: {n.related_url}")


if __name__ == "__main__":
    demo_usage()