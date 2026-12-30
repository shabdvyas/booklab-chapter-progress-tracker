"""Chapter Progress Tracker - pace, ETA and streaks for the book you are reading."""
from datetime import date, timedelta


class BookProgress:
    def __init__(self, title, chapter_pages):
        """chapter_pages: list of page counts per chapter."""
        self.title = title
        self.chapter_pages = chapter_pages
        self.total_pages = sum(chapter_pages)
        self.log = []  # (date, pages_read)

    def log_reading(self, day, pages):
        if pages <= 0:
            raise ValueError("pages must be positive")
        self.log.append((day, pages))
        self.log.sort()

    @property
    def pages_read(self):
        return min(sum(p for _, p in self.log), self.total_pages)

    @property
    def percent(self):
        return round(self.pages_read / self.total_pages * 100, 1)

    def current_chapter(self):
        acc = 0
        for i, pages in enumerate(self.chapter_pages, 1):
            acc += pages
            if self.pages_read < acc:
                return i, acc - self.pages_read  # chapter, pages left in it
        return len(self.chapter_pages), 0

    def avg_pages_per_day(self):
        if not self.log:
            return 0.0
        span = (self.log[-1][0] - self.log[0][0]).days + 1
        return round(self.pages_read / span, 1)

    def eta(self):
        remaining = self.total_pages - self.pages_read
        pace = self.avg_pages_per_day()
        if remaining == 0:
            return "Finished!"
        if pace == 0:
            return "No pace yet"
        days = -(-remaining // pace)  # ceil
        return f"{remaining} pages left, ~{int(days)} days at current pace, " \
               f"done by {self.log[-1][0] + timedelta(days=int(days))}"

    def streak(self):
        """Consecutive reading days ending at the last logged day."""
        days = sorted({d for d, _ in self.log})
        if not days:
            return 0
        streak, cursor = 1, days[-1]
        for d in reversed(days[:-1]):
            if (cursor - d).days == 1:
                streak, cursor = streak + 1, d
            else:
                break
        return streak

    def progress_bar(self, width=30):
        filled = int(width * self.pages_read / self.total_pages)
        return "[" + "#" * filled + "-" * (width - filled) + f"] {self.percent}%"


def main():
    book = BookProgress("Dune", [32, 28, 41, 35, 29, 44, 38, 30, 47, 33, 52, 40])
    start = date(2026, 12, 18)
    daily = [25, 30, 0, 42, 35, 28, 50, 33, 40, 45]  # 0 = skipped day
    print(f"=== Chapter Progress: {book.title} ({book.total_pages} pages, "
          f"{len(book.chapter_pages)} chapters) ===")
    for offset, pages in enumerate(daily):
        if pages:
            book.log_reading(start + timedelta(days=offset), pages)
    ch, left = book.current_chapter()
    print(book.progress_bar())
    print(f"Pages read: {book.pages_read}/{book.total_pages}")
    print(f"Currently in chapter {ch}, {left} pages to finish it")
    print(f"Average pace: {book.avg_pages_per_day()} pages/day")
    print(f"Current streak: {book.streak()} days")
    print("ETA:", book.eta())
    fastest = max(book.log, key=lambda x: x[1])
    print(f"Best day: {fastest[1]} pages on {fastest[0]}")


if __name__ == "__main__":
    main()
