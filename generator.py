"""Simple grade calculator demonstrating clean Python practices."""

from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


@dataclass
class Student:
    name: str
    scores: list[float]

    def average(self) -> float:
        """Return the mean score, raising ValueError if there are no scores."""
        if not self.scores:
            raise ValueError(f"{self.name} has no scores")
        return sum(self.scores) / len(self.scores)


def letter_grade(avg: float) -> str:
    """Map an average (0-100) to a letter grade."""
    for cutoff, grade in ((90, "A"), (80, "B"), (70, "C"), (60, "D")):
        if avg >= cutoff:
            return grade
    return "F"


def main() -> None:
    logging.basicConfig(level=logging.INFO)
    students = [Student("Asha", [92, 88, 95]), Student("Ravi", [])]

    for s in students:
        try:
            avg = s.average()
            print(f"{s.name}: {avg:.1f} ({letter_grade(avg)})")
        except ValueError as e:
            logger.warning("Skipping student: %s", e)


if __name__ == "__main__":
    main()