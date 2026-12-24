from dataclasses import dataclass, field
from pathlib import Path


@dataclass
class Chapter:
    number: int
    title: str
    sections: list[str] = field(default_factory=list)

    def to_markdown(self) -> str:
        lines = [f"## Fəsil {self.number}: {self.title}", ""]
        for idx, section in enumerate(self.sections, start=1):
            lines.append(f"### {self.number}.{idx}")
            lines.append(section.strip())
            lines.append("")
        return "\n".join(lines)


@dataclass
class Book:
    title: str
    author: str
    chapters: list[Chapter] = field(default_factory=list)

    def add_chapter(self, title: str, sections: list[str]) -> None:
        number = len(self.chapters) + 1
        self.chapters.append(Chapter(number=number, title=title, sections=sections))

    def build_markdown(self) -> str:
        header = [f"# {self.title}", f"**Müəllif:** {self.author}", "", "---", ""]
        body = "\n".join(ch.to_markdown() for ch in self.chapters)
        return "\n".join(header) + body

    def save(self, output_path: str = "book.md") -> Path:
        path = Path(output_path)
        path.write_text(self.build_markdown(), encoding="utf-8")
        return path


if __name__ == "__main__":
    book = Book(title="Rəqəmsal Qeydlər", author="Umudlu Nihat")
    book.add_chapter(
        title="Giriş",
        sections=[
            "Bu fəsildə əsas anlayışlar və qısa xülasə yer alır.",
            "Növbəti hissədə praktik nümunələrə keçid edilir.",
        ],
    )
    book.add_chapter(
        title="Praktika",
        sections=[
            "Kiçik addımlarla mətni strukturlaşdırmaq oxunaqlılığı artırır.",
        ],
    )

    saved_file = book.save("book.md")
    print(f"Hazırdır: {saved_file.resolve()}")
